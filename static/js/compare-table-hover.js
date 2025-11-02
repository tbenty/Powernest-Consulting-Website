(function () {
    function setupTable(table) {
        let currentIdx = -1;

        // Map column index -> URL from header anchor (if any)
        const urlByIndex = {};
        const headRow = table.tHead && table.tHead.rows && table.tHead.rows[0];
        if (headRow) {
            Array.from(headRow.cells).forEach((cell, idx) => {
                const a = cell.querySelector('a[href]');
                if (a && idx > 0) {
                    urlByIndex[idx] = a.href;
                }
            });
        }

        // Add a clickable cursor class to cells in columns that have URLs
        Object.keys(urlByIndex).forEach((k) => {
            const idx = parseInt(k, 10);
            Array.from(table.rows).forEach(row => {
                const cell = row.cells[idx];
                if (cell) cell.classList.add('col-clickable');
            });
        });

        function clear() {
            table.querySelectorAll('.col-hover').forEach(el => el.classList.remove('col-hover'));
        }

        function highlight(idx) {
            clear();
            if (idx <= 0) { // skip first column (Feature)
                currentIdx = -1;
                return;
            }
            Array.from(table.rows).forEach(row => {
                const cell = row.cells[idx];
                if (cell) cell.classList.add('col-hover');
            });
            currentIdx = idx;
        }

        // Hover highlight
        table.addEventListener('mousemove', (e) => {
            const cell = e.target.closest('td, th');
            if (!cell || !table.contains(cell)) return;
            const idx = cell.cellIndex;
            if (idx !== currentIdx) highlight(idx);
        });

        table.addEventListener('mouseleave', () => {
            clear();
            currentIdx = -1;
        });

        table.addEventListener('focusin', (e) => {
            const cell = e.target.closest('td, th');
            if (!cell) return;
            highlight(cell.cellIndex);
        });

        table.addEventListener('focusout', () => {
            setTimeout(() => {
                const active = document.activeElement;
                if (!active || !table.contains(active)) {
                    clear();
                    currentIdx = -1;
                } else {
                    const cell = active.closest('td, th');
                    if (cell) highlight(cell.cellIndex);
                }
            }, 0);
        });

        // Click-anywhere navigation per package column
        table.addEventListener('click', (e) => {
            const aEl = e.target.closest('a[href]');
            if (aEl) return; // let normal links work as-is
            const cell = e.target.closest('td, th');
            if (!cell || !table.contains(cell)) return;
            const idx = cell.cellIndex;
            if (idx <= 0) return; // ignore Feature column
            const url = urlByIndex[idx];
            if (url) {
                window.location.href = url;
            }
        });
    }

    document.addEventListener('DOMContentLoaded', function () {
        document.querySelectorAll('table.compare-table').forEach(setupTable);
    });
})();
