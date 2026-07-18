import json
import re
import os

def slugify(text):
    text = re.sub(r'\(.*?\)', '', str(text))
    text = text.strip().lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'\s+', '-', text)
    return text

with open('menu_data.json', 'r') as f:
    records = json.load(f)

categories = [
    "Starters", "Soups", "Salads", "Pasta", "Mandi", "Madhooth", "Kabza",
    "Biriyani", "Grills", "Tandoor", "Kerala", "Chinese", "Shawarma",
    "Bread Items", "Fried Rice", "Chicken Strips", "Noodles", "Broasted",
    "Burgers", "Shakes", "Mojitos", "Juice", "Desserts & Faloodas"
]

used_slugs = set()
for r in records:
    base_slug = slugify(r['Item'])
    if base_slug in used_slugs:
        base_slug = f"{base_slug}-{slugify(r['Category'])}"
    used_slugs.add(base_slug)
    r['slug'] = base_slug

# Build Category Cards
categories_html = ""
for cat in categories:
    cat_id = slugify(cat)
    categories_html += f"""
        <button data-cat="{cat_id}" class="cat-btn relative overflow-hidden rounded-2xl aspect-[4/3] flex flex-col items-center justify-center p-4 bg-gradient-to-br from-[#2A2A2A] to-[#111111] border border-richgold/20 hover:border-gold/60 transition-all duration-300 group shadow-lg active:scale-95">
            <div class="absolute inset-0 bg-gold opacity-0 group-hover:opacity-10 transition-opacity"></div>
            <h2 class="relative z-10 font-display text-xl sm:text-2xl text-ivory tracking-wider uppercase text-center group-hover:text-gold transition-colors">{cat}</h2>
            <div class="mt-2 w-8 h-[2px] bg-richgold group-hover:w-12 transition-all duration-300"></div>
        </button>
"""

records_by_cat = {cat: [] for cat in categories}
for r in records:
    c = r['Category']
    if c in records_by_cat:
        records_by_cat[c].append(r)

sections_html = ""
for cat in categories:
    cat_id = slugify(cat)
    
    sections_html += f"""
      <section id="content-{cat_id}" class="cat-content hidden opacity-0 translate-y-4 transition-all duration-300">
        <div class="flex items-center justify-between mb-6">
           <h2 class="font-display text-2xl text-gold tracking-wide uppercase">{cat}</h2>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">"""
        
    if not records_by_cat[cat]:
        sections_html += f"""
          <div class="col-span-full flex flex-col items-center justify-center py-20 text-center">
            <p class="font-display text-lg text-ivory/30 tracking-wider uppercase">{cat}</p>
            <p class="text-sm text-ivory/20 mt-2 font-body">Menu items coming soon</p>
          </div>"""
    else:
        for r in records_by_cat[cat]:
            base_img = f"assets/menu/{r['slug']}"
            if os.path.exists(base_img + ".png"):
                img_path = base_img + ".png"
            elif os.path.exists(base_img + ".jpeg"):
                img_path = base_img + ".jpeg"
            else:
                img_path = base_img + ".jpg"
            
            title = re.sub(r'\s*\(.*?\)', '', str(r['Item']))
            badge_html = ""
            if str(r.get('Signature/Custom', '')).strip().lower() == 'yes':
                badge_html = '<span class="absolute top-2 right-2 text-[10px] font-bold uppercase tracking-wider px-2 py-1 rounded bg-[#D4A017]/20 text-[#D4A017] border border-[#D4A017]/40 shadow-lg backdrop-blur-sm">Chef\'s Special</span>'
            
            price_val = str(r.get('Price (INR)', '')).strip()
            if price_val.lower() == 'as per season rate' or 'season' in price_val.lower():
                price_html = '<span class="font-semibold text-gold">Market Price</span>'
            elif '/' in price_val or 'QTR' in price_val or 'Half' in price_val:
                tiers = price_val.split('/')
                tiers_html = "".join([f'<span class="text-xs bg-charcoal px-2 py-1 rounded border border-richgold/20">{t.strip()}</span>' for t in tiers])
                price_html = f'<div class="flex flex-wrap gap-1 mt-1">{tiers_html}</div>'
            else:
                price_html = f'<span class="font-semibold text-gold">₹{price_val}</span>'

            sections_html += f"""
          <div class="menu-item relative flex gap-3 p-3 rounded-xl bg-[#2A2A2A] border border-transparent hover:border-[#D4A017]/40 transition-colors">
            {badge_html}
            <div class="w-24 h-24 flex-shrink-0 rounded-lg overflow-hidden bg-jetblack relative">
              <img src="{img_path}" alt="{title}" class="w-full h-full object-cover opacity-90 hover:opacity-100 transition-opacity" onerror="this.src='assets/logo.png'; this.classList.add('object-contain', 'p-4')"/>
              <div class="absolute inset-0 border border-white/5 rounded-lg pointer-events-none"></div>
            </div>
            <div class="flex flex-col flex-1 py-1">
              <h3 class="font-display text-lg tracking-wide text-ivory leading-tight pr-6">{title}</h3>
              <p class="text-xs text-ivory/60 font-body line-clamp-2 mt-1"></p>
              <div class="mt-auto pt-2 flex items-center justify-between">
                {price_html}
              </div>
            </div>
          </div>"""
            
    sections_html += """
        </div>
      </section>"""


html_template = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>BAIK Arabia — Multi Cuisine Arabic Restaurant</title>
  <meta name="description" content="Explore the digital menu of BAIK Arabia — premium multi cuisine Arabic restaurant featuring Mandi, Grills, Shawarma, and more." />
  <meta name="theme-color" content="#111111" />

  <!-- Google Fonts: Anton (display) + Inter (body) -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />

  <!-- Tailwind CSS via CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            gold:      '#FFC700',
            richgold:  '#D4A017',
            ivory:     '#F8F8F6',
            jetblack:  '#111111',
            charcoal:  '#2A2A2A',
          }},
          fontFamily: {{
            display: ['"Anton"', 'sans-serif'],
            body:    ['"Inter"', 'sans-serif'],
          }},
        }},
      }},
    }};
  </script>

  <style>
    @keyframes shimmer {{
      0%   {{ transform: translateX(-100%); }}
      100% {{ transform: translateX(200%); }}
    }}
    @keyframes logoAppear {{
      0%   {{ opacity: 0; transform: scale(0.85); }}
      100% {{ opacity: 1; transform: scale(1); }}
    }}
    @keyframes patternPulse {{
      0%, 100% {{ opacity: 0.04; }}
      50%      {{ opacity: 0.07; }}
    }}
    .shimmer-bar::after {{
      content: '';
      position: absolute;
      inset: 0;
      background: linear-gradient(90deg, transparent, rgba(255,199,0,0.6), transparent);
      animation: shimmer 1.6s ease-in-out infinite;
    }}
    .logo-appear {{
      animation: logoAppear 0.8s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }}
    .pattern-pulse {{
      animation: patternPulse 4s ease-in-out infinite;
    }}
    #logo {{
      transition: all 0.7s cubic-bezier(0.4, 0, 0.2, 1);
    }}
  </style>

  <!-- Vercel Web Analytics -->
  <script>
    window.va = window.va || function () {{ 
      (window.vaq = window.vaq || []).push(arguments); 
    }};
  </script>
  <script defer src="/_vercel/insights/script.js"></script>
</head>

<body class="bg-jetblack font-body text-ivory antialiased overflow-hidden">
  <div id="loading-screen" class="fixed inset-0 z-50 bg-jetblack flex flex-col items-center justify-center transition-opacity duration-500 ease-in-out">
    <div class="absolute inset-0 pattern-pulse pointer-events-none" style="opacity: 0.05; background-image: url('data:image/svg+xml;utf8,<svg xmlns=%22http://www.w3.org/2000/svg%22 width=%2260%22 height=%2260%22 viewBox=%220 0 60 60%22><path d=%22M30 0 L60 30 L30 60 L0 30Z%22 fill=%22none%22 stroke=%22%23D4A017%22 stroke-width=%220.5%22/><circle cx=%2230%22 cy=%2230%22 r=%2210%22 fill=%22none%22 stroke=%22%23D4A017%22 stroke-width=%220.3%22/><path d=%22M15 15 L45 15 L45 45 L15 45Z%22 fill=%22none%22 stroke=%22%23D4A017%22 stroke-width=%220.3%22/></svg>'); background-size: 60px 60px;"></div>
    <img id="logo" src="assets/logo.png" alt="BAIK Arabia" class="logo-appear z-10 w-48 sm:w-56 object-contain" />
    <div id="shimmer-bar" class="z-10 mt-8 w-40 h-[3px] rounded-full overflow-hidden bg-charcoal/60 shimmer-bar"></div>
  </div>

  <div id="menu-shell" class="opacity-0 translate-y-6 transition-all duration-500 ease-in-out min-h-screen flex flex-col">
    <nav id="navbar" class="sticky top-0 z-40 bg-jetblack/95 backdrop-blur-sm border-b border-richgold/20 px-4 py-3">
      <div class="max-w-lg mx-auto flex items-center gap-3">
        <button id="back-btn" class="hidden flex-shrink-0 w-10 h-10 items-center justify-center text-ivory hover:text-gold transition-colors bg-charcoal rounded-full border border-richgold/20">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"></path></svg>
        </button>
        <div id="logo-slot" class="flex-shrink-0 w-12 h-12 sm:w-14 sm:h-14"></div>
        <div class="flex flex-col">
          <span class="font-display text-lg sm:text-xl text-ivory tracking-wide leading-tight">BAIK ARABIA</span>
          <span class="text-[10px] sm:text-[11px] tracking-[0.18em] text-ivory/50 uppercase font-body font-medium">Multi Cuisine Arabic Restaurant</span>
        </div>
      </div>
      <div class="absolute bottom-0 left-0 right-0 h-[1px]" style="background: linear-gradient(90deg, transparent, #FFC700, #D4A017, transparent);"></div>
    </nav>

    <main class="flex-1 px-4 py-6 max-w-lg mx-auto w-full">
        <!-- Categories Grid -->
        <div id="categories-grid" class="grid grid-cols-2 gap-4">
{categories_html}
        </div>

        <!-- Items View -->
        <div id="items-view" class="hidden">
{sections_html}
        </div>
    </main>
  </div>

  <script>
    document.addEventListener('DOMContentLoaded', () => {{
      const loadingScreen = document.getElementById('loading-screen');
      const menuShell     = document.getElementById('menu-shell');
      const logo          = document.getElementById('logo');
      const logoSlot      = document.getElementById('logo-slot');
      
      const categoriesGrid = document.getElementById('categories-grid');
      const itemsView = document.getElementById('items-view');
      const backBtn = document.getElementById('back-btn');
      const catBtns = document.querySelectorAll('.cat-btn');
      const catContents = document.querySelectorAll('.cat-content');

      setTimeout(() => {{
        const logoRect = logo.getBoundingClientRect();
        const slotRect = logoSlot.getBoundingClientRect();
        const xDist = slotRect.left - logoRect.left;
        const yDist = slotRect.top - logoRect.top;
        const scaleRatio = slotRect.width / logoRect.width;

        loadingScreen.classList.remove('bg-jetblack');
        loadingScreen.style.backgroundColor = 'transparent';
        const shimmer = document.getElementById('shimmer-bar');
        if(shimmer) shimmer.style.opacity = '0';

        logo.style.transform = `translate(${{xDist}}px, ${{yDist}}px) scale(${{scaleRatio}})`;
        logo.style.transformOrigin = 'top left';

        setTimeout(() => {{
          logo.style.position = 'absolute';
          logo.style.left = '0';
          logo.style.top = '0';
          logo.style.width    = '100%';
          logo.style.height   = '100%';
          logo.style.transform = 'none';
          logoSlot.style.position = 'relative';
          logoSlot.appendChild(logo);

          menuShell.classList.remove('opacity-0', 'translate-y-6');
          menuShell.classList.add('opacity-100', 'translate-y-0');
          document.body.classList.remove('overflow-hidden');

          setTimeout(() => {{
            loadingScreen.remove();
          }}, 600);
        }}, 750);
      }}, 2000);

      // Category Navigation Logic
      catBtns.forEach(btn => {{
        btn.addEventListener('click', () => {{
            const catId = btn.dataset.cat;
            
            // Hide grid, show items view
            categoriesGrid.classList.add('hidden');
            itemsView.classList.remove('hidden');
            
            // Show Back button, hide logo slot
            backBtn.classList.remove('hidden');
            backBtn.classList.add('flex');
            logoSlot.classList.add('hidden');

            // Hide all sections, then show the targeted one
            catContents.forEach(content => {{
                if(content.id === 'content-' + catId) {{
                    content.classList.remove('hidden');
                    // animate in
                    setTimeout(() => {{
                        content.classList.remove('opacity-0', 'translate-y-4');
                        content.classList.add('opacity-100', 'translate-y-0');
                    }}, 50);
                }} else {{
                    content.classList.add('hidden');
                    content.classList.remove('opacity-100', 'translate-y-0');
                    content.classList.add('opacity-0', 'translate-y-4');
                }}
            }});
            
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }});
      }});

      backBtn.addEventListener('click', () => {{
          itemsView.classList.add('hidden');
          categoriesGrid.classList.remove('hidden');
          
          backBtn.classList.add('hidden');
          backBtn.classList.remove('flex');
          logoSlot.classList.remove('hidden');
          
          catContents.forEach(content => {{
              content.classList.add('hidden');
              content.classList.remove('opacity-100', 'translate-y-0');
              content.classList.add('opacity-0', 'translate-y-4');
          }});
          
          window.scrollTo({{ top: 0, behavior: 'smooth' }});
      }});
    }});
  </script>
</body>
</html>
"""

with open('index.html', 'w') as f:
    f.write(html_template)
    
print("Updated index.html with drill-down Categories layout.")
