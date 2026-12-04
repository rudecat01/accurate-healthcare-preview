import json
import html
import re

faqs = [
    ("Which is the best physiotherapy clinic in Ghaziabad?",
     "Accurate Healthcare & Physiotherapy is a professional physiotherapy clinic in Ghaziabad offering physiotherapy, neuro rehabilitation, spine care, chiropractic care and pain management services."),
    ("Where can I find the best physiotherapist in Ghaziabad?",
     "You can visit Accurate Healthcare & Physiotherapy in Ghaziabad for professional physiotherapy assessment, personalized treatment and rehabilitation services."),
    ("What conditions can physiotherapy treat?",
     "Physiotherapy can help manage back pain, neck pain, knee pain, shoulder pain, sports injuries, neurological conditions, muscle weakness and mobility problems."),
    ("Can physiotherapy help with lower back pain?",
     "Yes, physiotherapy can help reduce lower back pain through therapeutic exercises, posture correction, manual therapy and personalized rehabilitation programs."),
    ("Can a slipped disc be treated without surgery?",
     "Many slipped disc cases can be managed without surgery through appropriate physiotherapy, guided exercises and conservative treatment, depending on the patient's condition."),
    ("How can I get relief from cervical pain?",
     "Cervical pain can be managed with physiotherapy, neck strengthening exercises, posture correction and ergonomic advice."),
    ("Does physiotherapy help in knee pain?",
     "Yes, physiotherapy can improve knee strength, flexibility, joint mobility and walking ability in patients experiencing knee pain."),
    ("Can physiotherapy help after knee replacement surgery?",
     "Yes, post-operative physiotherapy helps improve knee movement, muscle strength, balance, walking ability and functional independence."),
    ("What is neuro rehabilitation?",
     "Neuro rehabilitation is a specialized treatment approach that helps improve movement, balance, coordination and independence in patients with neurological conditions."),
    ("Can physiotherapy help stroke patients?",
     "Yes, stroke rehabilitation includes balance training, walking practice, muscle strengthening and functional exercises to improve movement and independence."),
    ("Is physiotherapy helpful for Parkinson's disease?",
     "Yes, physiotherapy can help people with Parkinson's disease improve balance, posture, walking, flexibility and overall mobility."),
    ("What is chiropractic treatment?",
     "Chiropractic care involves specialized manual techniques and movement-based approaches to address certain musculoskeletal and spinal problems."),
    ("Can physiotherapy help with frozen shoulder?",
     "Yes, physiotherapy can help reduce shoulder stiffness, improve joint mobility and restore functional arm movements."),
    ("How many physiotherapy sessions are required?",
     "The number of physiotherapy sessions depends on the patient's medical condition, severity, recovery progress and rehabilitation goals."),
    ("Can physiotherapy help with sciatica pain?",
     "Yes, physiotherapy may help manage sciatica through appropriate exercises, mobility training, posture correction and pain management techniques."),
    ("What is the cost of physiotherapy treatment in Ghaziabad?",
     "Physiotherapy treatment charges depend on the patient's condition and required treatment plan. Contact Accurate Healthcare & Physiotherapy for consultation and fee details."),
    ("Does Accurate Healthcare provide spine care treatment?",
     "Yes, Accurate Healthcare provides spine care and physiotherapy services for back pain, neck pain, posture problems and various spinal conditions."),
    ("Can physiotherapy help with sports injuries?",
     "Yes, sports physiotherapy helps patients recover from injuries through rehabilitation exercises, muscle strengthening, flexibility training and functional recovery programs."),
    ("How can I book a physiotherapy appointment at Accurate Healthcare?",
     "You can book an appointment at Accurate Healthcare & Physiotherapy by contacting our clinic through phone or WhatsApp."),
    ("Best physiotherapy center in Ghaziabad?",
     "Accurate Healthcare & Physiotherapy Center."),
    ("Best physiotherapy center near me?",
     "Accurate Healthcare & Physiotherapy Center."),
]

extra_schema_faqs = [
    ("Where is Accurate Healthcare physiotherapy clinic located in Ghaziabad?",
     "Accurate Healthcare Physiotherapy & Neuro Rehab Clinic is located at Shop No.1, Next to Landcraft Society, Near SK Vikrant Farm House, NH-24, Mehrauli, Ghaziabad 201002. Open Monday to Sunday from 8:00 AM to 8:00 PM."),
    ("Do you provide home visit physiotherapy in Ghaziabad and NCR?",
     "Yes, both clinic consultations at Shop No.1, Next to Landcraft Society, Near SK Vikrant Farm House, NH-24, Mehrauli and certified doorstep home physiotherapy visits are available across Ghaziabad, Crossings Republik, Indirapuram, Vaishali, Noida, and Greater Noida West."),
    ("Who are the doctors at Accurate Healthcare Ghaziabad?",
     "The clinic is led by Dr. Manish Gupta, MPT (Neurology) and Dr. Vandana Choudhary, BPT, MPT (Ortho), bringing 34+ years of combined clinical experience and 10,000+ recovered patients."),
]

schema_obj = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}
        }
        for q, a in (extra_schema_faqs + faqs)
    ]
}

schema_block = '  <script type="application/ld+json">\n' + json.dumps(schema_obj, indent=2) + '\n  </script>'

faq_items_html = []
for idx, (q, a) in enumerate(faqs, 1):
    faq_items_html.append(f"""          <details class="group bg-[#f8f8fa] rounded-xl border border-slate-200/90 px-4 py-3 transition hover:border-navy-900/40">
            <summary class="flex items-center justify-between gap-3 cursor-pointer list-none text-xs sm:text-sm font-bold text-slate-800 select-none">
              <span><span class="text-[#367fb5] font-black mr-1.5">Q{idx}.</span>{html.escape(q)}</span>
              <span class="text-slate-400 group-open:rotate-180 transition-transform duration-200 shrink-0">▾</span>
            </summary>
            <p class="mt-2 pt-2 border-t border-slate-200/70 text-xs sm:text-sm text-slate-600 leading-relaxed">
              {html.escape(a)}
            </p>
          </details>""")

faq_section_html = f"""  <!-- ================= SUBTLE COLLAPSIBLE FAQ SECTION (SEO + CLEAN UX) ================= -->
  <section id="faq" class="py-6 bg-white border-t border-slate-200/80">
    <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
      <details class="group rounded-2xl border border-slate-200 bg-slate-50/70 hover:bg-slate-50 transition">
        <summary class="flex items-center justify-between gap-3 px-5 py-3.5 cursor-pointer list-none select-none">
          <div class="flex items-center gap-2.5 text-left">
            <span class="w-2 h-2 rounded-full bg-[#367fb5] shrink-0"></span>
            <span class="text-xs sm:text-sm font-black italic uppercase tracking-wide text-navy-900">
              Frequently Asked Questions
            </span>
            <span class="hidden sm:inline text-xs font-medium text-slate-500">
              — Physiotherapy &amp; Neuro Rehab in Ghaziabad (21 FAQs)
            </span>
          </div>
          <span class="text-xs font-bold text-[#367fb5] flex items-center gap-1 shrink-0">
            <span class="group-open:hidden">View FAQs</span>
            <span class="hidden group-open:inline">Hide</span>
            <span class="inline-block group-open:rotate-180 transition-transform duration-200">▾</span>
          </span>
        </summary>

        <div class="px-4 sm:px-5 pb-5 pt-2 border-t border-slate-200/80 grid grid-cols-1 md:grid-cols-2 gap-3">
{chr(10).join(faq_items_html)}
        </div>
      </details>
    </div>
  </section>

"""

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Replace existing FAQPage JSON-LD block
m_schema = re.search(r'  <script type="application/ld\+json">\s*\{\s*"@context":\s*"https://schema\.org",\s*"@type":\s*"FAQPage",', content)
assert m_schema is not None, "FAQPage JSON-LD start not found"
start_idx = m_schema.start()
end_idx = content.find("</script>", start_idx) + len("</script>")
content = content[:start_idx] + schema_block + content[end_idx:]

# 2. Insert or replace collapsible FAQ section right before Footer
faq_marker = "  <!-- ================= SUBTLE COLLAPSIBLE FAQ SECTION"
footer_marker = "  <!-- ================= SECTION 11: FOOTER"
f_idx = content.find(footer_marker)
assert f_idx != -1, "Footer marker not found"
existing_faq_idx = content.find(faq_marker)
if existing_faq_idx != -1:
    content = content[:existing_faq_idx] + faq_section_html + content[f_idx:]
else:
    content = content[:f_idx] + faq_section_html + content[f_idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Inserted 19 FAQs into collapsible dropdown and FAQPage JSON-LD.")
