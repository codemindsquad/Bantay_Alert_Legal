# Bantay Alert legal website

A responsive, static information website for Bantay Alert System in Hinunangan, Southern Leyte. The design follows the institutional masthead, navigation, navy banner, and Aptos / Inter typography of the [Southern Leyte State University website](https://southernleytestateu.edu.ph/index.php/en/).

## Pages

- `index.html` — application information, policy directory, and support contact.
- `privacy_policy.html` — the Privacy Policy, with its original December 4, 2026 revision date.
- `data_deletion.html` — account and personal-data deletion instructions, including the original email draft link.
- `terms-of-service.html` — all 12 Terms and Conditions sections, version 1.0, effective June 14, 2026.

The layout update preserves the legal document wording, dates, section anchors, and account-consent information.

## Preview locally

From this directory, run:

```powershell
python -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765`. No build step or package installation is required. The HTML files can also be opened directly in a browser.

## Publish to GitHub Pages

Publish **all four HTML files and the entire `assets/` directory together** to the branch configured for GitHub Pages. The HTML files share `assets/site.css`, `assets/site.js`, the brand graphics, and a locally hosted font; they are no longer single-file documents.

Keep the existing filenames so application links and Meta policy URLs continue working. The data-deletion filename is `data_deletion.html` (with an underscore). Check the homepage and each policy URL while signed out after deployment.

The site uses no analytics, advertising pixels, third-party scripts, or remote font requests. The small local script handles the mobile menu and compact section index. With JavaScript disabled, navigation and all legal content remain available. Email links open the user's email application and do not submit requests on their own.

## Maintain the content and design

The terms originate from `lib/data/terms_and_conditions.dart` in the separate Flutter application. When the app's legal text changes, carry the updated section text, version, and effective date into `terms-of-service.html`. The Flutter exporter (`dart tool/export_terms_page.dart`) produces the former standalone layout; do not overwrite this redesigned page with its output without reapplying the shared website structure.

Read `DESIGN.md` before changing visual styles. Shared components are static HTML in each page, so update all four headers and footers together. Layout, colors, dark-mode styles, and print styles live in `assets/site.css`.

Inter is self-hosted under the SIL Open Font License; see `assets/fonts/OFL.txt`. Aptos is used when installed on the visitor's device. The brand graphics are original SVG artwork for this site; the university's seal and imagery are not included.

Local browser captures and validation artifacts belong in the ignored `output/` directory.
