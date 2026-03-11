from fpdf import FPDF
from datetime import datetime, timedelta

def generate_certificate(record, modules=None):
    # Calculate Validity Date (+365 days)
    train_date = datetime.strptime(record['training_date'], "%Y-%m-%d")
    validity_date = train_date + timedelta(days=365)
    
    pdf = FPDF(orientation="L", format="A4")
    pdf.add_page()
    
    # --- DESIGN: Elegant Double Border ---
    # Outer Navy Blue Border
    pdf.set_line_width(2)
    pdf.set_draw_color(0, 51, 102) 
    pdf.rect(10, 10, 277, 190)
    
    # Inner Gold Border
    pdf.set_line_width(0.5)
    pdf.set_draw_color(218, 165, 32) 
    pdf.rect(14, 14, 269, 182)

    # --- CONTENT ---
    pdf.set_y(35)
    
    # Main Title
    pdf.set_text_color(0, 51, 102) # Navy Blue
    pdf.set_font("helvetica", "B", 36)
    pdf.cell(0, 20, "CERTIFICATE OF COMPLETION", align="C", new_x="LMARGIN", new_y="NEXT")
    
    # Subtitle
    pdf.set_text_color(100, 100, 100) # Gray
    pdf.set_font("helvetica", "I", 16)
    pdf.cell(0, 15, "This is proudly presented to", align="C", new_x="LMARGIN", new_y="NEXT")
    
    pdf.ln(5)
    
    # Participant Name
    pdf.set_text_color(0, 0, 0) # Black
    pdf.set_font("helvetica", "B", 32)
    pdf.cell(0, 15, record['name'].upper(), align="C", new_x="LMARGIN", new_y="NEXT")
    
    # Underline for name
    pdf.set_draw_color(218, 165, 32) # Gold
    pdf.line(80, pdf.get_y(), 217, pdf.get_y())
    
    pdf.ln(10)
    
    # Training Details
    pdf.set_text_color(50, 50, 50)
    pdf.set_font("helvetica", "", 14)
    pdf.cell(0, 8, f"For successfully fulfilling the requirements of the {record['training_type']} Training.", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Company: {record['company']}   |   Department: {record['department']}", align="C", new_x="LMARGIN", new_y="NEXT")
    
    # Conditional Rendering for Recurrent Training Modules
    if record['training_type'] == "Recurrent" and modules:
        pdf.ln(5)
        pdf.set_font("helvetica", "B", 12)
        pdf.cell(0, 8, "Completed Modules:", align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("helvetica", "", 12)
        # Join modules into a single comma-separated string to save space
        modules_str = ", ".join(modules)
        pdf.cell(0, 8, modules_str, align="C", new_x="LMARGIN", new_y="NEXT")
    else:
        pdf.ln(15) # Keep spacing consistent if no modules
        
    # --- SIGNATURES & DATES ---
    pdf.set_y(150)
    pdf.set_text_color(0, 0, 0)
    
    # Left Side: Date
    pdf.set_font("helvetica", "B", 12)
    pdf.set_x(40)
    pdf.cell(60, 8, train_date.strftime('%B %d, %Y'), align="C")
    
    # Right Side: Signature
    pdf.set_x(197)
    pdf.cell(60, 8, "Jane Doe", align="C", new_x="LMARGIN", new_y="NEXT")
    
    # Signature Lines
    pdf.set_draw_color(0, 0, 0)
    pdf.line(40, 158, 100, 158)   # Date Line
    pdf.line(197, 158, 257, 158)  # Signature Line
    
    # Labels under lines
    pdf.set_font("helvetica", "", 10)
    pdf.set_y(160)
    pdf.set_x(40)
    pdf.cell(60, 8, f"Valid Until: {validity_date.strftime('%B %d, %Y')}", align="C")
    pdf.set_x(197)
    pdf.cell(60, 8, "Training Director", align="C")
            
    return bytes(pdf.output())