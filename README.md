# RNT Steel Detail Website

A professional, multi-page static website for RNT Steel Detailing Inc. built with HTML5, CSS3, and Vanilla JavaScript.

## 🚀 Features

- **Responsive Design**: Fully mobile-responsive layout that adapts beautifully across desktop, tablet, and mobile devices.
- **Dynamic Theming**: Built-in Light/Dark mode toggle with `localStorage` persistence.
- **Performance Optimized**: Lighthouse optimized with explicit image dimensions, `fetchpriority` loading for above-the-fold content, and deferred loading for off-screen assets.
- **SEO Friendly**: Includes canonical tags, OpenGraph metadata, a dedicated `sitemap.xml`, and JSON-LD structured data for local business indexing.
- **Serverless Contact Form**: Integrated with FormSubmit.co to securely route customer inquiries directly to the company inbox without requiring a backend server.
- **Custom UI Components**: Glassmorphism navigation, dynamic counters, intersection-observer scroll animations, and CSS grid layouts.

## 📁 Project Structure

- `index.html` - Homepage
- `about.html` - About Us
- `services.html` - Main Services Hub
  - `ssd.html` - Structural Steel Detailing
  - `msd.html` - Miscellaneous Steel Detailing
  - `estimation.html` - Estimation & Material Take-off
  - `connection.html` - Connection Design
  - `rnd.html` - Research & Development
  - `cnc.html` - CNC & BIM Support
- `projects.html` - Portfolio
- `contact.html` - Contact Form & Location Map
- `style.css` - Global styles, variables, utility classes, and media queries
- `shared.js` - Global JavaScript handling the dynamic navbar, footer injection, theme toggling, and scroll animations
- `sitemap.xml` - XML sitemap for search engine crawlers

## 🛠️ Development & Regeneration

This project utilizes a Python script (`gen.py`) as a lightweight static site generator for the service pages.

If you need to make structural updates to all 6 service pages simultaneously:
1. Edit the template structure within `gen.py`.
2. Run the script: `python3 gen.py`
3. The script will automatically regenerate `ssd.html`, `msd.html`, `estimation.html`, `connection.html`, `rnd.html`, and `cnc.html` with the updated layouts.

## 🌐 Deployment

This site consists entirely of static assets and can be hosted on any standard web server or static hosting provider (e.g., GitHub Pages, Netlify, Vercel, standard cPanel hosting).

To deploy:
1. Upload all `.html`, `.css`, `.js`, `.xml`, and `.png` files to your web root (`public_html` or `www` folder).
2. For the contact form, ensure the email address `sales@rntsteeldetail.com` has been verified via FormSubmit.co.
