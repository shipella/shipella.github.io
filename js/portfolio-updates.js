(function () {
    'use strict';
    var dialog = document.getElementById('project-preview-dialog');
    if (!dialog) return;
    var image = document.getElementById('project-preview-image');
    var title = document.getElementById('project-preview-title');
    var error = document.getElementById('preview-error');
    var trigger = null;

    function pageScrolling(enabled) {
        if (window.jQuery && window.jQuery.fn.pagepiling) {
            window.jQuery.fn.pagepiling.setAllowScrolling(enabled);
            window.jQuery.fn.pagepiling.setKeyboardScrolling(enabled);
        }
    }

    document.querySelectorAll('.project-preview').forEach(function (button) {
        button.addEventListener('click', function () {
            if (typeof dialog.showModal !== 'function') {
                window.open(button.dataset.preview, '_blank', 'noopener');
                return;
            }
            trigger = button;
            title.textContent = button.dataset.previewTitle;
            image.alt = 'Enlarged preview of ' + button.dataset.previewTitle;
            error.hidden = true;
            image.hidden = false;
            image.src = button.dataset.preview;
            pageScrolling(false);
            dialog.showModal();
        });
    });
    image.addEventListener('error', function () {
        image.hidden = true;
        error.hidden = false;
    });
    dialog.querySelector('.preview-close').addEventListener('click', function () {
        dialog.close();
    });
    dialog.addEventListener('keydown', function (event) {
        // The viewer has one control; keep Tab and Shift+Tab on that control.
        if (event.key === 'Tab') {
            event.preventDefault();
            dialog.querySelector('.preview-close').focus();
        }
    });
    dialog.addEventListener('click', function (event) {
        var rect = dialog.getBoundingClientRect();
        if (event.target === dialog &&
            (event.clientX < rect.left || event.clientX > rect.right ||
             event.clientY < rect.top || event.clientY > rect.bottom)) {
            dialog.close();
        }
    });
    dialog.addEventListener('close', function () {
        pageScrolling(true);
        if (trigger) trigger.focus({ preventScroll: true });
    });
}());
