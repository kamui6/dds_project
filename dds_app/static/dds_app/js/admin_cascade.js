/*
 * Каскадная фильтрация в стандартной админке Django:
 * - select "Категория" фильтруется по выбранному "Тип"
 * - select "Подкатегория" фильтруется по выбранной "Категория"
 * Использует тот же DRF API, что и основной фронтенд (/api/categories/, /api/subcategories/).
 */
(function () {
    function onReady(fn) {
        if (document.readyState !== 'loading') fn();
        else document.addEventListener('DOMContentLoaded', fn);
    }

    async function fetchJSON(url) {
        const resp = await fetch(url);
        if (!resp.ok) return [];
        return await resp.json();
    }

    function fillSelect(select, items, selectedId) {
        const current = selectedId || select.value;
        select.innerHTML = '<option value="">---------</option>';
        items.forEach(function (item) {
            const opt = document.createElement('option');
            opt.value = item.id;
            opt.textContent = item.name;
            if (String(item.id) === String(current)) opt.selected = true;
            select.appendChild(opt);
        });
    }

    onReady(function () {
        const typeSelect = document.getElementById('id_type');
        const categorySelect = document.getElementById('id_category');
        const subcategorySelect = document.getElementById('id_subcategory');

        if (!typeSelect || !categorySelect || !subcategorySelect) return;

        const initialCategory = categorySelect.value;
        const initialSubcategory = subcategorySelect.value;

        async function refreshCategories(keepSelected) {
            const typeId = typeSelect.value;
            if (!typeId) {
                fillSelect(categorySelect, []);
                return;
            }
            const items = await fetchJSON('/api/categories/?type=' + typeId);
            fillSelect(categorySelect, items, keepSelected ? initialCategory : null);
        }

        async function refreshSubcategories(keepSelected) {
            const categoryId = categorySelect.value;
            if (!categoryId) {
                fillSelect(subcategorySelect, []);
                return;
            }
            const items = await fetchJSON('/api/subcategories/?category=' + categoryId);
            fillSelect(subcategorySelect, items, keepSelected ? initialSubcategory : null);
        }

        typeSelect.addEventListener('change', function () {
            refreshCategories(false).then(function () { refreshSubcategories(false); });
        });
        categorySelect.addEventListener('change', function () {
            refreshSubcategories(false);
        });

        // При первой загрузке формы редактирования — сохраняем текущие значения
        if (typeSelect.value) {
            refreshCategories(true).then(function () { refreshSubcategories(true); });
        }
    });
})();
