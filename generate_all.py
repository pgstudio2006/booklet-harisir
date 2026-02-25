import openpyxl
import os

def generate_header(title="Electronics Project Booklet", part="Part 1"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} - {part}</title>
  <link rel="stylesheet" href="booklet-style.css">
</head>
<body>
<!-- ============ COVER PAGE ============ -->
<div class="page cover-page">
  <div class="cover-badge">Hands-On Learning</div>
  <div class="cover-dots">
    <span style="background: var(--accent)"></span>
    <span style="background: var(--accent2)"></span>
    <span style="background: var(--accent3)"></span>
    <span style="background: var(--accent4)"></span>
  </div>
  <h1 class="cover-title">Electronics<br>Project Booklet</h1>
  <p class="cover-subtitle">{part} - Comprehensive Learning Guide</p>
  <img class="cover-image" src="booklet_cover.png" alt="Electronics Cover" onerror="this.style.display='none'">
  <p style="font-size:14px; opacity:0.7; margin-top: 10px;">Hands-On Circuits &bull; Practical Knowledge</p>
  <p class="cover-footer">© 2026 &bull; School Electronics Lab</p>
</div>
"""

def generate_toc(projects, page_offset):
    toc_items = []
    page = page_offset
    colors = ['var(--accent)', 'var(--accent2)', 'var(--accent3)', 'var(--accent4)']
    styles = ['linear-gradient(135deg, var(--accent), #00a884)', 
              'linear-gradient(135deg, var(--accent2), #0090b0)',
              'linear-gradient(135deg, var(--accent3), #5a42e0)',
              'linear-gradient(135deg, var(--accent4), #e04040)']
    
    for i, p in enumerate(projects):
        color = colors[i % 4]
        style = styles[i % 4]
        num_str = f"{p['id']:02d}"
        
        toc_items.append(f"""
    <li class="toc-item" style="border-left-color: {color};">
      <div class="toc-num" style="background: {style};">{num_str}</div>
      <div class="toc-info">
        <h3>{p['title']}</h3>
        <p>Learn and build the {p['title']} circuit</p>
      </div>
      <span class="toc-page-num">{page:02d}</span>
    </li>""")
        page += 2

    toc_html = f"""
<!-- ============ TABLE OF CONTENTS ============ -->
<div class="page toc-page">
  <div class="toc-header">
    <h2>Table of Contents</h2>
    <p>Navigate through your learning journey</p>
  </div>
  <ul class="toc-list">
    {''.join(toc_items)}
  </ul>
  <div style="margin-top:20px; padding:24px; background:var(--gray-50); border-radius:var(--radius); border-left:4px solid var(--accent);">
    <p style="font-size:13px; color:var(--gray-600); line-height:1.7;">
      <strong style="color:var(--primary);">📘 How to Use This Booklet</strong><br>
      Each project includes a detailed description, components list, circuit diagram, source code (if applicable), and learning outcomes.
    </p>
  </div>
</div>
"""
    return toc_html

def get_project_content(p):
    pid = p['id']
    title = p['title']
    level = p['level']
    
    # Defaults
    image = "default_circuit.png"
    desc = f"In this project, you will learn how to build a '{title}'. This circuit demonstrates fundamental principles of electronics, control, and automation. By assembling the components and writing/understanding the control logic, you will gain hands-on experience in building practical, real-world systems."
    components = [
        ("Arduino UNO / Microcontroller × 1", "var(--accent2)"),
        ("Connecting Breadboard × 1", "var(--accent5)"),
        ("Jumper Wires (Assorted)", "var(--accent3)"),
        ("Required Sensors/Actuators", "var(--accent)"),
        ("Resistors and Capacitors", "var(--accent4)"),
        ("Power Source (USB/Battery)", "var(--gray-300)")
    ]
    code = f"// Setup and Logic for {title}\nvoid setup() {{\n  // Initialize pins and sensors\n  Serial.begin(9600);\n}}\n\nvoid loop() {{\n  // Main logic and operation\n  delay(100);\n}}"
    how_it_works = [
        "<strong>Initialization:</strong> The microcontroller sets up the connected sensors and actuators.",
        "<strong>Input Processing:</strong> The circuit reads data from its inputs (switches, sensors).",
        "<strong>Logic:</strong> A specific control logic dictates how the inputs map to the outputs.",
        "<strong>Output Actuation:</strong> The system drives the outputs (LEDs, motors, buzzers).",
        "<strong>Iteration:</strong> The process repeats in a continuous loop for real-time operation."
    ]
    outcomes = [
        ("✅ Understanding the core components of the system", "g", "rgba(0,212,170,0.08)", "#059669"),
        ("✅ Interfacing different electronic modules", "b", "rgba(0,180,216,0.08)", "#0077B6"),
        ("✅ Implementing control logic", "p", "rgba(123,97,255,0.08)", "#5B21B6"),
        ("✅ Troubleshooting circuit connections", "r", "rgba(255,107,107,0.08)", "#DC2626"),
        ("✅ Real-world problem solving", "g", "rgba(0,212,170,0.08)", "#059669")
    ]
    
    # Overrides for specific projects 1 to 4
    if pid == 1:
        image = "led_blink_circuit.png"
        desc = "The LED Blink project is the classic 'Hello World' of electronics..."
        components = [("Arduino UNO × 1","var(--accent2)"),("LED (Green) × 1","var(--accent)"),("220Ω Resistor × 1","var(--accent4)"),("Breadboard × 1","var(--accent5)"),("Jumper Wires × 2","var(--accent3)"),("USB Cable × 1","var(--gray-300)")]
        code = "int ledPin = 13;\nvoid setup() {\n  pinMode(ledPin, OUTPUT);\n}\nvoid loop() {\n  digitalWrite(ledPin, HIGH);\n  delay(1000);\n  digitalWrite(ledPin, LOW);\n  delay(1000);\n}"
        how_it_works = ["<strong>Power Supply:</strong> 5V via USB.", "<strong>Digital Output:</strong> Pin 13 sends signals.", "<strong>Resistor Protection:</strong> 220Ω limits current."]
    elif pid == 2:
        image = "traffic_light_circuit.png"
        desc = "Traffic light simulation using the versatile 555 Timer IC and CD4017 Decade Counter..."
        components = [("555 Timer IC × 1","var(--accent4)"),("CD4017 Counter × 1","var(--accent3)"),("Red, Yellow, Green LEDs","#DC2626"),("Resistors & Capacitor","var(--accent2)"),("Breadboard","var(--accent5)"),("9V Battery","var(--gray-300)")]
        code = "// NO CODE REQUIRED. Hardware Timer and Counter."
        how_it_works = ["<strong>555 Timer as Oscillator:</strong> Configured in astable mode.", "<strong>CD4017 Decade Counter:</strong> Advances 1 per clock pulse.", "<strong>LED Sequencing:</strong> Output lines drive Green, Yellow, Red."]
    elif pid == 3:
        image = "push_button_circuit.png"
        desc = "Teaches you how to use a push button to toggle an LED on and off with state management..."
        components = [("Arduino UNO × 1","var(--accent2)"),("Push Button × 1","var(--accent3)"),("LED × 1","var(--accent)"),("220Ω & 10KΩ Resistors","var(--accent4)"),("Breadboard","var(--accent5)"),("Jumper Wires","var(--gray-300)")]
        code = "int btn=2; int led=13; bool st=false; bool lst=false;\nvoid setup() { pinMode(btn, INPUT); pinMode(led, OUTPUT); }\nvoid loop() {\n  bool cur=digitalRead(btn);\n  if(cur && !lst) { st=!st; digitalWrite(led,st); }\n  lst=cur; delay(50);\n}"
        how_it_works = ["<strong>Pull-Down:</strong> 10K resistor prevents floating pin.", "<strong>Rising Edge:</strong> Detects LOW to HIGH transition.", "<strong>Debouncing:</strong> 50ms delay ignores mechanical bouncing noise."]
    elif pid == 4:
        image = "buzzer_alarm_circuit.png"
        desc = "Build a smart alarm system that uses an LDR to detect changes in light..."
        components = [("Arduino UNO × 1","var(--accent2)"),("Piezo Buzzer × 1","var(--accent4)"),("LDR Sensor × 1","var(--accent)"),("10KΩ & 220Ω Resistors","var(--accent5)"),("Breadboard & LED","var(--accent3)"),("Jumper Wires","var(--gray-300)")]
        code = "int ldr=A0; int buz=8; int led=13;\nvoid setup() { pinMode(buz,OUTPUT); pinMode(led,OUTPUT); Serial.begin(9600); }\nvoid loop() {\n  if(analogRead(ldr)<300) { digitalWrite(buz,HIGH); digitalWrite(led,HIGH); }\n  else { digitalWrite(buz,LOW); digitalWrite(led,LOW); }\n}"
        how_it_works = ["<strong>Voltage Divider:</strong> LDR and 10K resistor mapping light to voltage.", "<strong>ADC Conversion:</strong> Converts voltage to digital 0-1023.", "<strong>Threshold Logic:</strong> Triggers alarm if under threshold."]

    theme_colors = ['green', 'blue', 'purple', 'red']
    icons = ['💡', '🚦', '🔘', '🔔', '🔌', '📡', '⚙️', '⚡', '🔋', '🔬']
    
    theme = theme_colors[pid % 4]
    icon = icons[pid % len(icons)]

    comp_html = ""
    for cName, cBg in components:
        comp_html += f'<div class="component-chip"><span class="dot" style="background:{cBg}"></span> {cName}</div>'

    hiw_html = "".join([f"<li>{x}</li>" for x in how_it_works])
    out_html = "".join([f'<div class="learning-item" style="background:{bg}; color:{tc}">{txt}</div>' for txt, cl, bg, tc in outcomes])

    page_1 = f"""
<!-- ============ PROJECT {pid:02d} ============ -->
<div class="page project-page">
  <div class="project-header {theme}">
    <span class="project-num">Project {pid:02d}</span>
    <h1 class="project-title">{title}</h1>
    <span class="project-level">⚡ {level} Level</span>
    <span class="header-icon">{icon}</span>
  </div>
  <div class="project-body">
    <div class="section-title"><span class="icon {theme}">📝</span> Project Description</div>
    <p class="description">{desc}</p>
    
    <div class="section-title"><span class="icon {theme}">🔧</span> Components Required</div>
    <div class="components-grid">{comp_html}</div>

    <div class="section-title"><span class="icon {theme}">⚡</span> Circuit Diagram</div>
    <div class="circuit-container">
      <img src="{image}" alt="{title} Circuit Diagram" onerror="this.src='default_circuit.png'">
    </div>
  </div>
</div>
"""
    page_2 = f"""
<div class="page project-page">
  <div class="project-header {theme}" style="padding:25px 50px 20px;">
    <span class="project-num" style="font-size:12px;">Project {pid:02d} — Continued</span>
    <h1 class="project-title" style="font-size:26px;">{title}</h1>
  </div>
  <div class="project-body">
    <div class="section-title"><span class="icon {theme}">💻</span> Code/Logic</div>
    <div class="code-block">
      <span class="code-lang">Hardware/Software Logic</span>
      <pre>{code}</pre>
    </div>

    <div class="section-title"><span class="icon {theme}">⚙️</span> How It Works</div>
    <div class="how-it-works"><ol>{hiw_html}</ol></div>

    <div class="section-title" style="margin-top:24px;"><span class="icon {theme}">🎯</span> Key Learning Outcomes</div>
    <div class="learning-box">{out_html}</div>
  </div>
</div>
"""
    return page_1 + page_2

def generate_footer():
    return "</body></html>"

def main():
    wb = openpyxl.load_workbook(r'c:\Users\Parthrajsinh Gohil\Documents\booklet harisir\List_of_Projects_Modified-3.xlsx')
    ws = wb.active

    projects = []
    # Project 1 to 50
    for i, row in enumerate(ws.iter_rows(min_row=2, max_row=51, values_only=True), 1):
        level = row[0] if row[0] else 'Basic'
        title = row[1] if row[1] else f'Project {i}'
        projects.append({'id': i, 'level': level, 'title': title})

    parts = [
        {"file": 'booklet_part1_1-20.html', "title": "Part 1 (Projects 1-20)", "range": (0, 20)},
        {"file": 'booklet_part2_21-30.html', "title": "Part 2 (Projects 21-30)", "range": (20, 30)},
        {"file": 'booklet_part3_31-40.html', "title": "Part 3 (Projects 31-40)", "range": (30, 40)},
        {"file": 'booklet_part4_41-50.html', "title": "Part 4 (Projects 41-50)", "range": (40, 50)}
    ]

    for part in parts:
        with open(r'c:\Users\Parthrajsinh Gohil\Documents\booklet harisir\\' + part["file"], 'w', encoding='utf-8') as f:
            proj_subset = projects[part["range"][0]:part["range"][1]]
            f.write(generate_header(part["title"], part["title"]))
            f.write(generate_toc(proj_subset, 3)) # page 3 is the first project
            for p in proj_subset:
                f.write(get_project_content(p))
            f.write(generate_footer())
            print(f"Generated {part['file']} smoothly.")

if __name__ == '__main__':
    main()
