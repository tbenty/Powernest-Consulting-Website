(function () {
    function ready(fn) { if (document.readyState !== 'loading') { fn(); } else { document.addEventListener('DOMContentLoaded', fn); } }
    ready(function () {
        const roots = Array.from(document.querySelectorAll('.carousel'));
        if (!roots.length) return;

        roots.forEach((root) => {
            const track = root.querySelector('.carousel-track');
            if (!track) return;
            const slides = Array.from(track.children);
            const prev = root.querySelector('.carousel-arrow.prev');
            const next = root.querySelector('.carousel-arrow.next');
            let index = Math.max(0, slides.findIndex(s => s.classList.contains('is-active')));
            // Auto-advance configuration (random interval between 10-15s by default)
            const minInterval = parseInt(root.dataset.intervalMin || '10000', 10);
            const maxInterval = parseInt(root.dataset.intervalMax || '10000', 10);
            let autoTimer = null;

            function clamp(i) {
                const len = slides.length;
                return (i + len) % len;
            }

            function setViewportHeight() {
                const viewport = root.querySelector('.carousel-viewport');
                const active = slides[index];
                if (viewport && active) {
                    const h = active.offsetHeight;
                    viewport.style.height = h + 'px';
                }
            }

            function setTrackPosition() {
                const active = slides[index];
                if (!active) return;
                const x = active.offsetLeft;
                track.style.transform = 'translateX(' + (-x) + 'px)';
            }

            function update() {
                setTrackPosition();
                slides.forEach((s, i) => {
                    s.classList.toggle('is-active', i === index);
                });
                setViewportHeight();
            }

            function layout() {
                const viewport = root.querySelector('.carousel-viewport');
                if (!viewport) return;
                const w = viewport.clientWidth;
                slides.forEach(s => {
                    s.style.width = w + 'px';
                });
                setTrackPosition();
                setViewportHeight();
            }

            function pauseAuto() {
                if (autoTimer) {
                    clearTimeout(autoTimer);
                    autoTimer = null;
                }
            }

            function nextDelay() {
                const span = Math.max(0, maxInterval - minInterval);
                return minInterval + (span ? Math.floor(Math.random() * (span + 1)) : 0);
            }

            function scheduleAuto() {
                if (slides.length <= 1) return; // nothing to cycle
                pauseAuto();
                autoTimer = setTimeout(() => {
                    index = clamp(index + 1);
                    update();
                    scheduleAuto();
                }, nextDelay());
            }

            function manualPrev() {
                pauseAuto();
                index = clamp(index - 1);
                update();
                scheduleAuto();
            }

            function manualNext() {
                pauseAuto();
                index = clamp(index + 1);
                update();
                scheduleAuto();
            }

            prev && prev.addEventListener('click', manualPrev);
            next && next.addEventListener('click', manualNext);

            // Keyboard support
            root.addEventListener('keydown', (e) => {
                if (e.key === 'ArrowLeft') { manualPrev(); }
                if (e.key === 'ArrowRight') { manualNext(); }
            });

            // Make carousel focusable for keyboard users
            root.tabIndex = 0;

            // Pause/resume on hover/focus/touch
            root.addEventListener('mouseenter', pauseAuto);
            root.addEventListener('mouseleave', scheduleAuto);
            root.addEventListener('focusin', pauseAuto);
            root.addEventListener('focusout', scheduleAuto);
            root.addEventListener('touchstart', pauseAuto, { passive: true });
            root.addEventListener('touchend', scheduleAuto, { passive: true });

            // Respect page/tab visibility
            document.addEventListener('visibilitychange', () => {
                if (document.hidden) pauseAuto(); else scheduleAuto();
            });

            // Initialize sizes after layout
            layout();
            window.addEventListener('resize', layout);

            // Start auto-advance
            scheduleAuto();
        });
    });
})();
