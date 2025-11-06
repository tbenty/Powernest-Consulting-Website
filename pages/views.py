from django.shortcuts import render, redirect
from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage, BadHeaderError
from django.http import HttpResponse
from django.utils import timezone
from django.urls import reverse
import logging
import os
import re

try:
    # Optional mapping of prettified school names to URLs
    from config.visited_school_links import SCHOOL_LINKS  # type: ignore
except Exception:  # pragma: no cover
    SCHOOL_LINKS = {}

try:
    # Central testimonials list used by Home carousel and Reviews page
    from config.testimonials import TESTIMONIALS  # type: ignore
except Exception:  # pragma: no cover
    TESTIMONIALS = []


def home(request):
    return render(request, 'pages/home.html', {"testimonials": TESTIMONIALS})


def about(request):
    return render(request, 'pages/about.html')


def services(request):
    return render(request, 'pages/services.html')


def services_compare(request):
    return render(request, 'pages/services_compare.html')


def services_package_flight(request):
    return render(request, 'pages/services_package_flight.html')


def services_package_soar(request):
    return render(request, 'pages/services_package_soar.html')


def services_package_ultimate(request):
    return render(request, 'pages/services_package_ultimate.html')


def services_transfer_packages(request):
    return render(request, 'pages/services_transfer.html')


def services_package_infinity(request):
    return render(request, 'pages/services_package_infinity.html')


def reviews(request):
    return render(request, 'pages/reviews.html', {"testimonials": TESTIMONIALS})


def colleges_visited(request):
    # Build list of logo image paths under static/img/Visited Schools with human-friendly names
    visited_dir = os.path.join(
        settings.BASE_DIR, 'static', 'img', 'Visited Schools')

    def prettify_name(filename: str) -> str:
        base = os.path.splitext(filename)[0]
        # Replace underscores/hyphens with spaces
        name = re.sub(r"[_\-]+", " ", base)
        # Remove dimensions like 400x400 or 0x0
        name = re.sub(r"\b\d{1,4}\s*x\s*\d{1,4}\b", " ", name, flags=re.I)
        # Remove bracketed parts
        name = re.sub(r"[\[\]\(\)\{\}]", " ", name)
        # Drop common junk tokens
        junk_tokens = [
            r"edited", r"copy", r"final", r"v\d+", r"logo", r"seal", r"mark", r"transparent",
            r"white", r"black", r"official", r"square", r"round", r"icon", r"profile", r"avatar",
            r"_?\d{6,}",  # long numeric ids
        ]
        name = re.sub(r"\b(" + "|".join(junk_tokens) + r")\b",
                      " ", name, flags=re.I)
        # Remove tokens like 1200px or 512px
        name = re.sub(r"\b\d+px\b", " ", name, flags=re.I)
        # Remove common format words that sometimes appear in base names
        name = re.sub(r"\b(svg|png|jpg|jpeg|gif|webp|avif)\b",
                      " ", name, flags=re.I)
        # Collapse whitespace
        name = re.sub(r"\s+", " ", name).strip()
        if not name:
            name = base
        # Title-case with some small words lowercased and common acronyms preserved
        small = {"of", "and", "the", "at", "for", "in", "on", "de", "la"}
        acronyms = {
            "MIT", "NYU", "UCLA", "UC", "UT", "SMU", "USC", "UCSB", "UCI", "UCR", "UCSF", "UCSD",
            "UCD", "TCU", "UTSA", "UTEP", "UMASS", "UNC", "NCSU", "FSU", "UCF", "UF", "BYU", "LSU",
            "ASU", "UO", "OU", "OSU", "MSU", "PSU", "RIT", "RPI"
        }
        words = name.split()
        titled = []
        for w in words:
            if w.upper() in acronyms:
                titled.append(w.upper())
            elif w.lower() in small:
                titled.append(w.lower())
            else:
                titled.append(w.capitalize())
        return " ".join(titled)

    logos = []
    try:
        if os.path.isdir(visited_dir):
            for fname in sorted(os.listdir(visited_dir)):
                lower = fname.lower()
                if lower.endswith((".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif", ".svg")):
                    pretty = prettify_name(fname)
                    # Find URL by prettified name (case-insensitive exact match)
                    url = None
                    if SCHOOL_LINKS:
                        # Exact key or case-insensitive
                        if pretty in SCHOOL_LINKS:
                            url = SCHOOL_LINKS.get(pretty)
                        else:
                            # Try case-insensitive lookup
                            for k, v in SCHOOL_LINKS.items():
                                if k.casefold() == pretty.casefold():
                                    url = v
                                    break
                    logos.append({
                        "path": os.path.join('img', 'Visited Schools', fname),
                        "name": pretty,
                        "url": url,
                    })
    except Exception:
        logos = []

    return render(request, 'pages/colleges_visited.html', {"logos": logos})


def contact(request):
    # Lazy import to avoid circulars
    from .forms import ContactForm

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            subject = f"{name} Inquired About Services from Power Nest Consulting"
            body = (
                f"From: {name}\n"
                f"Email: {email}\n\n"
                f"Message:\n{message}\n"
            )

            # Log email attempt in production for debugging
            backend = getattr(settings, 'EMAIL_BACKEND', '<unset>')
            from_email = getattr(settings, 'DEFAULT_FROM_EMAIL',
                                 None) or 'no-reply@powernest.local'
            to_list = getattr(settings, 'CONTACT_EMAIL_TO',
                              ['troybenty@gmail.com'])
            logging.info(
                f"Contact form: name={name}, email={email}, backend={backend}, from={from_email}, to={to_list}")

            # Use Resend API if key is set (avoids SMTP port blocks on Railway)
            resend_key = getattr(settings, 'RESEND_API_KEY', '').strip()
            if resend_key:
                try:
                    import resend
                    resend.api_key = resend_key
                    params = {
                        "from": from_email,
                        "to": to_list,
                        "subject": subject,
                        "text": body,
                        "reply_to": email,
                    }
                    response = resend.Emails.send(params)
                    logging.info(f"Email sent via Resend: response={response}")
                except Exception as e:
                    logging.exception(
                        f"Error sending via Resend: {e.__class__.__name__}: {e}")
                    if settings.DEBUG:
                        messages.error(
                            request, f"Sending failed (Resend): {e.__class__.__name__}: {e}")
                    else:
                        messages.error(
                            request, 'Sorry, we could not send your message right now. Please try again shortly.')
                    return render(request, 'pages/contact.html', {'form': form})
            else:
                # Fallback to Django SMTP backend (original flow)
                try:
                    msg = EmailMessage(
                        subject=subject,
                        body=body,
                        from_email=from_email,
                        to=to_list,
                        reply_to=[email],
                    )
                    sent_count = msg.send(fail_silently=False)
                    logging.info(
                        f"Email sent via Django SMTP: sent_count={sent_count}, to={to_list}")
                except BadHeaderError:
                    logging.error("BadHeaderError in contact form")
                    messages.error(
                        request, 'Invalid header found. Please try again.')
                    return render(request, 'pages/contact.html', {'form': form})
                except Exception as e:
                    # Log full exception details in production
                    logging.exception(
                        f"Error sending contact email: {e.__class__.__name__}: {e}")
                    if settings.DEBUG:
                        messages.error(
                            request, f"Sending failed: {e.__class__.__name__}: {e}")
                    else:
                        messages.error(
                            request, 'Sorry, we could not send your message right now. Please try again shortly.')
                    return render(request, 'pages/contact.html', {'form': form})

            messages.success(
                request, 'Thanks! Your message has been sent. We’ll be in touch soon.')
            return redirect('contact')
        else:
            # Fall through to render with errors
            return render(request, 'pages/contact.html', {'form': form})
    else:
        form = ContactForm()
        return render(request, 'pages/contact.html', {'form': form})


# --- Simple SEO endpoints: robots.txt and sitemap.xml ---
def robots_txt(request):
    lines = [
        "User-agent: *",
        "Allow: /",
        "Sitemap: https://www.powernestconsulting.com/sitemap.xml",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


def sitemap_xml(request):
    # Construct a minimal sitemap listing key pages
    domain = "https://www.powernestconsulting.com"
    named_routes = [
        'home', 'about', 'services', 'services_compare',
        'services_package_infinity', 'services_package_ultimate',
        'services_package_soar', 'services_package_flight',
        'services_transfer_packages', 'reviews', 'colleges_visited', 'contact',
    ]
    urls = []
    for name in named_routes:
        try:
            urls.append(f"{domain}{reverse(name)}")
        except Exception:
            # Skip any routes that fail to resolve
            pass

    xml_parts = [
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>",
        "<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">",
    ]
    lastmod = timezone.now().date().isoformat()
    for loc in urls:
        xml_parts.extend([
            "  <url>",
            f"    <loc>{loc}</loc>",
            f"    <lastmod>{lastmod}</lastmod>",
            "    <changefreq>weekly</changefreq>",
            "    <priority>0.8</priority>",
            "  </url>",
        ])
    xml_parts.append("</urlset>")
    return HttpResponse("\n".join(xml_parts), content_type="application/xml")


def indexnow_key(request):
    """Serve IndexNow key file at /<key>.txt when INDEXNOW_KEY is set.

    The response body must equal the key value exactly.
    """
    key = getattr(settings, 'INDEXNOW_KEY', '')
    if not key:
        return HttpResponse(status=404)
    return HttpResponse(key, content_type="text/plain")
