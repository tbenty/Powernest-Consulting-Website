# Vercel Apex Redirect

This tiny project redirects the apex domain `powernestconsulting.com` to `https://www.powernestconsulting.com` using Vercel.

## What it does
- Permanent redirects (308) from apex to the `www` subdomain
- Covers the root path `/` and all paths `/(.*)`

## Deploy steps (any of these paths works)

### Option A: Vercel Dashboard (no CLI)
1. Create a new project in Vercel named `powernest-apex-redirect`.
2. When asked for a repository, you can either:
   - Import this folder, or
   - Create a new empty project and add the `vercel.json` contents from this folder.
3. After the project exists, open Settings → Domains → Add: `powernestconsulting.com`.
4. Choose "Use External DNS".
5. In Wix DNS, set A record for `@` to `76.76.21.21` (Vercel apex IP).
6. Wait a few minutes. Vercel will automatically issue an HTTPS certificate.
7. Verify `https://powernestconsulting.com` returns a 308 to `https://www.powernestconsulting.com`.

### Option B: Vercel CLI
If you prefer CLI and have permissions:

```bash
# from the repo root
cd "apex-redirect-vercel"
# login (browser prompt)
vercel login
# first deploy (answers: scope, project name, root directory = current, etc.)
vercel
# set production alias
vercel --prod
# add domain to project (if not added via dashboard)
vercel domains add powernestconsulting.com
```

Then update Wix DNS:
- Host/Name: `@`
- Type: `A`
- Value: `76.76.21.21`
- TTL: `1 Hour`

## Keep existing `www` setup
- Do not change the `www` CNAME pointing to Railway (`f8updn7y.up.railway.app`).

## Cleanups (optional)
- Remove apex domain from Netlify and Railway to avoid confusion.
