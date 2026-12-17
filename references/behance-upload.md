# Uploading to the Behance editor

Only with the author's explicit "go". Work in the author's own browser where they are signed in to Behance. Never type their password.

## New project

1. Open `https://www.behance.net/portfolio/editor`.
2. **File input.** The "Image" button opens the system file dialog, which an agent cannot use. Patch it before clicking:
   ```js
   const orig = HTMLInputElement.prototype.click;
   HTMLInputElement.prototype.click = function () {
     if (this.type === 'file') { this.setAttribute('data-agent', '1'); this.setAttribute('aria-label', 'agent file input'); document.body.appendChild(this); return; }
     return orig.call(this);
   };
   ```
   Then click "Image", find the input by its label and hand it the files with your browser tool's file-upload action. Upload 3–5 files per call; extensions often limit one call to 10 MB.
3. **Check that every file finished.** Wrap `XMLHttpRequest` and record each upload request. A file is done only when its multipart upload completed with status 200 (`CompleteMultipartUpload`, or a POST with `uploadId` returning 200). If one did not finish, saving later fails with "image source URL missing" and the publish dialog closes silently.
   ```js
   window.__up = [];
   const o = XMLHttpRequest.prototype.open, s = XMLHttpRequest.prototype.send;
   XMLHttpRequest.prototype.open = function (m, u) { this.__m = m; this.__u = u; return o.apply(this, arguments); };
   XMLHttpRequest.prototype.send = function () { this.addEventListener('loadend', () => window.__up.push([this.__m, String(this.__u).slice(0, 120), this.status])); return s.apply(this, arguments); };
   ```
4. **Check the order.** Draw each module image into a 4×3 canvas in the editor and compare the average colours with the local files (PIL `resize((4, 3))`).
5. **Text block.** "Text", then fill the `contenteditable` with `document.execCommand('insertHTML', false, html)`, links included.
6. **Styles.** Background in the case colour, spacing between modules 0, so the frames join.
7. **Settings dialog.**
   - Categories first. "Done" in the categories panel resets a title and description already typed.
   - Then the title, up to 55 characters.
   - Then tags, pressing Enter after each.
   - Then the description. Read the `textarea` value afterwards; typing can double it. Set the value directly if it did.
   - Watch the `createProject` / `updateProject` response.
8. **Save as draft** in the header. Careful: once every required field of a draft is filled, "Publish" in the header publishes at once, without a dialog.
9. **Cover.** In the settings, "Edit cover image" → "+" → upload → crop. The author can also do this by hand in a minute.
10. Close the tabs you opened.

## Editing an existing project

- Open the project, then "Edit".
- To delete a module from a script, click its `.delete.module-control-btn`. There is no confirm dialog, so check the module first.
- New images are added at the end; move them with the module arrows or delete and re-add in order.
- Save with "Update project" inside the settings dialog.
- Before deleting old modules, get the author's permission and list what goes.
