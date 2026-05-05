import os

BASE = "/home/ansari/Desktop/Keshav/rnt-steel-website"

sidebar = """<div class="service-sidebar">
<div class="sidebar-card"><h3>All Services</h3><ul>
<li><a href="ssd.html" {ssd_active}>SSD – Structural Steel Detailing</a></li>
<li><a href="msd.html" {msd_active}>MSD – Miscellaneous Steel Detailing</a></li>
<li><a href="estimation.html" {est_active}>Estimation &amp; Material Take-off</a></li>
<li><a href="connection.html" {con_active}>Connection Design</a></li>
<li><a href="rnd.html" {rnd_active}>R &amp; D</a></li>
<li><a href="cnc.html" {cnc_active}>CNC &amp; BIM Support</a></li>
</ul></div>
<div class="sidebar-card cta-card"><h3>RNT Steel Detail</h3><p>We build your dream. Contact us for detailed information.</p><a href="contact.html" class="btn" style="background:#fff;color:var(--primary)"><i class="fas fa-phone"></i> Contact Us</a></div>
</div>"""

how = """<h2>How We Do It</h2>
<div class="how-grid">
<div class="how-item card" style="padding:20px"><h4>Quality Workmanship</h4><p>We provide quality workmanship and exemplary client service employing people of the highest integrity and skill.</p></div>
<div class="how-item card" style="padding:20px"><h4>Deep Work Ethic</h4><p>Honesty, clear vision, hard work and imagination have been integral parts of our steady growth since 2012.</p></div>
<div class="how-item card" style="padding:20px"><h4>Trust Culture</h4><p>We have created a culture that promotes Trust, producing a team that excels at what they do.</p></div>
</div>"""

def make_page(filename, title, hero, desc, content, key, hero_img, grid_imgs):
    keys = ["ssd","msd","est","con","rnd","cnc"]
    actives = {f"{k}_active": 'class="active"' if k == key else '' for k in keys}
    sb = sidebar.format(**actives)
    
    # Hero image - optimized for LCP (no lazy loading, fetchpriority high)
    hero_img_html = f'<div class="service-hero-img"><img src="{hero_img}" alt="{title}" width="900" height="400" fetchpriority="high"></div>'
    
    grid_html = ""
    if grid_imgs:
        imgs = "".join([f'<img src="{img[0]}" alt="{img[1]}" width="500" height="300" loading="lazy">' for img in grid_imgs])
        grid_html = f'<div class="service-img-grid">{imgs}</div>'
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
    <title>{title} – RNT Steel Detail</title>
    <meta name="description" content="{desc}">
    <link rel="icon" href="logo.png">
    
    <!-- Preconnect for Performance -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="preload" href="https://images.unsplash.com" as="image">
    
    <!-- Fonts with display swap -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Outfit:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <link rel="stylesheet" href="style.css">
    
    <!-- SEO Structured Data -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@type": "Service",
      "serviceType": "{title}",
      "provider": {{
        "@type": "LocalBusiness",
        "name": "RNT Steel Detail"
      }}
    }}
    </script>
</head>
<body>
<div id="nav-placeholder"></div>
<section class="page-hero"><div class="container"><h1>{hero}</h1><div class="breadcrumb"><a href="index.html">Home</a><span>/</span><a href="services.html">Services</a><span>/</span><span>{title}</span></div></div></section>

<section class="service-detail">
<div class="container"><div class="service-detail-grid">
<div class="service-main">
{hero_img_html}
{content}
{grid_html}
{how}
</div>
{sb}
</div></div>
</section>

<div id="footer-placeholder"></div>
<script src="shared.js"></script>
<script>initShared('services');</script>
</body>
</html>"""
    with open(os.path.join(BASE, filename), "w") as f:
        f.write(html)
    print(f"Created {filename}")

# SSD
make_page("ssd.html", "SSD – Structural Steel Detailing",
    'SSD – <span class="gradient-text">Structural Steel</span> Detailing',
    "Professional structural steel detailing services from RNT Steel Detail.",
    """<p>Our structural steel detailing services provide comprehensive fabrication-ready documentation for steel structures of all complexities. We create precise shop drawings and erection plans that ensure seamless coordination between design, fabrication, and field erection teams.</p>
<p>We are accredited to conduct work in accordance with major industry bodies such as AISC and NISD. Our accreditations provide you with the confidence and peace of mind that your structures are designed and detailed to the highest standards of safety and compliance.</p>
<h2>Service Features</h2>
<ul>
<li>Anchor Bolt Plans &amp; Column Reactions</li>
<li>Erection Drawings with piece marks</li>
<li>Shop Detail Drawings for fabrication</li>
<li>3D Model Development &amp; Visualization</li>
<li>Bill of Materials &amp; CNC data files</li>
<li>AISC/NISD Standards Compliance</li>
</ul>""", "ssd",
    "https://images.unsplash.com/photo-1565008447742-97f6f38c985c?w=900&h=400&fit=crop",
    [
        ("https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=500&h=300&fit=crop", "Steel beams being erected"),
        ("https://images.unsplash.com/photo-1508450859948-4e04fabaa4ea?w=500&h=300&fit=crop", "Structural steel framework"),
        ("https://images.unsplash.com/photo-1541888946425-d81bb19240f5?w=500&h=300&fit=crop", "Steel construction site"),
        ("https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=500&h=300&fit=crop", "Modern steel building architecture"),
    ])

# MSD
make_page("msd.html", "MSD – Miscellaneous Steel Detailing",
    'MSD – <span class="gradient-text">Miscellaneous Steel</span> Detailing',
    "Expert miscellaneous steel detailing for stairs, railings, ladders, platforms and custom metalwork.",
    """<p>Our miscellaneous steel detailing services cover all non-structural steel components including stairs, railings, ladders, platforms, gratings, and custom architectural metalwork. We ensure every detail meets safety standards and aesthetic requirements.</p>
<p>At RNT, we have decades of experience in consistently delivering the reliable and timely services our clients need. Our experts can help you prepare your people for industry demands, enhance returns from your production and manufacturing assets, and expand your reach to new global markets.</p>
<h2>Service Features</h2>
<ul>
<li>Staircase &amp; Railing Detailing</li>
<li>Platform &amp; Walkway Design</li>
<li>Ladder &amp; Cage Details</li>
<li>Grating Plans &amp; Schedules</li>
<li>Canopies &amp; Awnings</li>
</ul>""", "msd",
    "https://images.unsplash.com/photo-1590496793929-36417d3117de?w=900&h=400&fit=crop",
    [
        ("https://images.unsplash.com/photo-1590069261209-f8e9b8642343?w=500&h=300&fit=crop", "Industrial steel staircase and railings"),
        ("https://images.unsplash.com/photo-1504328345606-18bbc8c9d7d1?w=500&h=300&fit=crop", "Steel welding and fabrication work"),
        ("https://images.unsplash.com/photo-1565008447742-97f6f38c985c?w=500&h=300&fit=crop", "Steel framing and construction"), # Replaced broken image
        ("https://images.unsplash.com/photo-1541888946425-d81bb19240f5?w=500&h=300&fit=crop", "Steel framework detail"), # Replaced broken image
    ])

# Estimation
make_page("estimation.html", "Estimation &amp; Material Take-off",
    '<span class="gradient-text">Estimation</span> &amp; Material Take-off',
    "Accurate cost estimation and material take-off services from RNT Steel Detail.",
    """<p>Our estimation and material take-off services provide accurate quantity surveys and cost analyses that help you optimize project budgets, streamline procurement, and reduce waste. We leverage advanced software tools to deliver precise material lists and comprehensive cost breakdowns for projects of any scale.</p>
<h2>Service Features</h2>
<ul>
<li>Detailed Quantity Surveys</li>
<li>Comprehensive Cost Estimation &amp; Analysis</li>
<li>Material Optimization Reports</li>
<li>Bid Preparation Support</li>
<li>Budget Forecasting &amp; Planning</li>
</ul>""", "est",
    "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?w=900&h=400&fit=crop",
    [
        ("https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=500&h=300&fit=crop", "Cost estimation spreadsheets and calculations"),
        ("https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=500&h=300&fit=crop", "Budget analysis and project estimation"),
        ("https://images.unsplash.com/photo-1507925921958-8a62f3d1a50d?w=500&h=300&fit=crop", "Engineering plans and material quantities"),
        ("https://images.unsplash.com/photo-1590496793929-36417d3117de?w=500&h=300&fit=crop", "Steel material at warehouse"),
    ])

# Connection Design
make_page("connection.html", "Connection Design",
    '<span class="gradient-text">Connection</span> Design',
    "Engineered connection designs ensuring structural integrity and code compliance.",
    """<p>Our connection design services ensure structural integrity through expertly engineered connections that comply with international building codes. We provide comprehensive design calculations, detailed drawings, and complete documentation for all types of structural steel connections.</p>
<p>Our experienced engineers optimize material usage while maintaining required safety factors, providing cost-effective solutions without ever compromising structural performance or safety margins.</p>
<h2>Service Features</h2>
<ul>
<li>Moment &amp; Shear Connection Design</li>
<li>Base Plate &amp; Anchor Bolt Design</li>
<li>Bracing Connection Engineering</li>
<li>Splice &amp; Bearing Connection Design</li>
<li>Code Compliance Verification (AISC, Eurocode)</li>
</ul>""", "con",
    "https://images.unsplash.com/photo-1508450859948-4e04fabaa4ea?w=900&h=400&fit=crop",
    [
        ("https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=500&h=300&fit=crop", "Structural steel erection with connections"),
        ("https://images.unsplash.com/photo-1541888946425-d81bb19240f5?w=500&h=300&fit=crop", "Steel structure framing"),
        ("https://images.unsplash.com/photo-1504328345606-18bbc8c9d7d1?w=500&h=300&fit=crop", "Welded steel connection fabrication"),
        ("https://images.unsplash.com/photo-1507925921958-8a62f3d1a50d?w=500&h=300&fit=crop", "Engineering connection blueprints"), # Replaced wrong image
    ])

# R&D
make_page("rnd.html", "R &amp; D",
    'Research &amp; <span class="gradient-text">Development</span>',
    "Pioneering R&D in steel detailing methodologies with cutting-edge technologies.",
    """<p>Our R&amp;D division pioneers new methodologies in steel detailing, exploring cutting-edge technologies and innovative approaches to deliver next-generation solutions for complex structural challenges.</p>
<h2>Focus Areas</h2>
<ul>
<li>Advanced 3D Modeling Technologies</li>
<li>Process Automation &amp; Optimization</li>
<li>Industry Standards Development</li>
<li>Software Integration Research</li>
<li>Sustainable Design Practices</li>
</ul>""", "rnd",
    "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=900&h=400&fit=crop",
    [
        ("https://images.unsplash.com/photo-1507925921958-8a62f3d1a50d?w=500&h=300&fit=crop", "Engineering research and planning"),
        ("https://images.unsplash.com/photo-1565008447742-97f6f38c985c?w=500&h=300&fit=crop", "Construction site innovation"),
        ("https://images.unsplash.com/photo-1541888946425-d81bb19240f5?w=500&h=300&fit=crop", "Modern steel frameworks"),
        ("https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?w=500&h=300&fit=crop", "Research and data analysis"),
    ])

# CNC & BIM
make_page("cnc.html", "CNC &amp; BIM Support",
    'CNC &amp; <span class="gradient-text">BIM Support</span>',
    "Advanced CNC file generation and BIM support bridging design and fabrication.",
    """<p>Our CNC and BIM support services bridge the gap between design intent and physical fabrication. We generate accurate CNC files and provide comprehensive Building Information Modeling coordination to ensure seamless digital-to-physical workflows.</p>
<p>With advanced expertise in multiple BIM platforms, we help clients integrate their structural steel models into larger building coordination efforts, ensuring clash-free construction and optimized material usage across all project disciplines.</p>
<h2>Service Features</h2>
<ul>
<li>CNC File Generation (DSTV/NC1)</li>
<li>BIM Model Development (LOD 300-400)</li>
<li>Clash Detection &amp; Resolution</li>
<li>4D/5D BIM Integration</li>
<li>IFC Export &amp; Model Sharing</li>
</ul>""", "cnc",
    "https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=900&h=400&fit=crop",
    [
        ("https://images.unsplash.com/photo-1590496793929-36417d3117de?w=500&h=300&fit=crop", "Steel fabrication facility"),
        ("https://images.unsplash.com/photo-1507925921958-8a62f3d1a50d?w=500&h=300&fit=crop", "BIM model and engineering documents"),
        ("https://images.unsplash.com/photo-1508450859948-4e04fabaa4ea?w=500&h=300&fit=crop", "Structural BIM coordination in real life"),
        ("https://images.unsplash.com/photo-1541888946425-d81bb19240f5?w=500&h=300&fit=crop", "Steel construction implementation"),
    ])

print("All 6 service pages regenerated with valid images and SEO fixes!")
