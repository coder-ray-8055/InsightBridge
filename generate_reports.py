from pathlib import Path
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from docx import Document
from docx.shared import Inches as DI, Pt as DP, RGBColor as DC

ROOT=Path(__file__).resolve().parent
out=ROOT/'outputs'
m=pd.read_csv(out/'model_comparison.csv').set_index('model')
b=pd.read_csv(out/'business_metrics.csv').set_index('baseline')
best=m.loc['Holt-Winters']
reduction=b.loc['Seasonal Naive','relative_mae_reduction_percent']
question='Should the business use daily sales forecasts instead of a simple historical baseline to support short-term inventory and sales planning?'
navy='102337'; teal='087F8C'; slate='64748B'; pale='F8FAFC'; white='FFFFFF'; line='DCE5EA'
r=Presentation(); r.slide_width=Inches(13.33333); r.slide_height=Inches(7.5)
r.core_properties.author='Ray'; r.core_properties.title='InsightBridge — Turning Data into Business Decisions'
def color(c): return RGBColor.from_string(c)
def box(s,x,y,w,h,fill):
    shape=s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb=color(fill); shape.line.fill.background()
    return shape
def txt(s,x,y,w,h,t,size=23,c=navy,bold=False):
    sh=s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf=sh.text_frame; tf.clear(); tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    p=tf.paragraphs[0]; p.text=t; p.font.name='Aptos'; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=color(c)
    return sh
def base(num,kicker,title):
    s=r.slides.add_slide(r.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=color(pale)
    box(s,0,0,13.33333,.12,teal)
    txt(s,.65,.39,8,.3,kicker.upper(),12,teal,True)
    txt(s,.65,.92,12.1,1.22,title,34,navy,True)
    box(s,.65,6.95,12.03,.012,line)
    txt(s,.65,7.08,8,.22,'InsightBridge  /  SalesCast • Workora Task 07 • Ray',11,slate)
    txt(s,12.05,7.08,.7,.22,f'{num:02d} / 05',11,slate,True)
    return s
def card(s,x,y,w,h,heading,body):
    box(s,x,y,w,h,white); box(s,x,y,.07,h,teal)
    txt(s,x+.23,y+.2,w-.45,.38,heading,19,teal,True)
    txt(s,x+.23,y+.72,w-.46,h-.82,body,21,navy)
s=base(1,'The business question','Daily sales forecasts could support better short-term planning')
box(s,.65,2.22,12.03,2.28,navy)
txt(s,.98,2.48,11.35,.32,'DECISION FOR THE RETAIL OPERATIONS MANAGER',14,'81D6DA',True)
txt(s,.98,2.99,11.35,1.15,question,29,white,True)
card(s,.65,4.88,5.87,1.65,'Why it matters','Reliable estimates help teams prepare for changing daily sales.')
card(s,6.8,4.88,5.88,1.65,'Decision to evaluate','Test forecast-assisted planning against a simple historical rule.')
s=base(2,'The data','731 days of sales data allow an eight-week forecasting test')
txt(s,.65,2.12,12,.38,'Daily retail sales in rupees • January 2024 to December 2025',19,slate)
s.shapes.add_picture(str(out/'figures/dataset_timeline.png'), Inches(.78), Inches(2.75), width=Inches(11.75))
box(s,.65,5.91,12.03,.72,white)
txt(s,.9,6.06,11.6,.4,'Synthetic practice data. Forecasts use sales history through 5 Nov 2025 only.',21,navy)
s=base(3,'The main finding',f'The best tested forecast reduced average error by {reduction:.1f}%')
s.shapes.add_picture(str(out/'figures/model_comparison.png'), Inches(.65), Inches(2.28), width=Inches(8.3))
box(s,9.25,2.33,3.42,3.95,navy)
txt(s,9.5,2.62,2.95,.4,'BEST TESTED METHOD',13,'81D6DA',True)
txt(s,9.5,3.12,2.95,.65,'Holt-Winters',23,white,True)
txt(s,9.5,3.88,2.95,.9,f'₹{best.mae_rupees:,.0f}',40,white,True)
txt(s,9.5,4.95,2.95,1.12,'Average absolute daily sales miss over 56 unseen days.',19,white)
txt(s,.65,6.45,12,.31,'Comparison baseline: repeat the last week’s sales for each weekday.',15,slate)
s=base(4,'The recommendation','A controlled pilot is the next step before wider adoption')
txt(s,.65,2.02,12,.44,'Proposed four-week pilot  •  Owner: retail operations manager',21,slate)
card(s,.65,2.72,3.85,2.5,'01  Daily','Generate forecasts from real sales. Use them with current inventory and operational inputs.')
card(s,4.73,2.72,3.85,2.5,'02  Weekly','Track average absolute errors. Compare the forecast with the existing simple planning baseline.')
card(s,8.81,2.72,3.87,2.5,'03  Week four','Review accuracy and usefulness. Expand only after real-data validation supports adoption.')
box(s,.65,5.67,12.03,.91,navy)
txt(s,.9,5.9,11.6,.51,'Inventory quantities also require product-level demand, stock and lead times.',21,white)
s=base(5,'The limitations','The forecast is promising, but real-business validation is still needed')
box(s,.65,2.3,4.08,3.65,navy)
txt(s,.95,2.53,3.5,.42,'EVALUATED ERROR',14,'81D6DA',True)
txt(s,.95,3.15,3.5,1,f'{best.mape_percent:.2f}%',47,white,True)
txt(s,.95,4.45,3.45,1.38,'Average absolute percentage difference from actual daily sales.',23,white)
card(s,5.0,2.3,7.68,1.69,'Limited evidence','Synthetic practice data and only 56 unseen days. Future conditions may differ.')
card(s,5.0,4.24,7.68,1.71,'Operational validation required','Real inventory outcomes were unmeasured. Monitor forecasts with human oversight.')
txt(s,.65,6.29,12,.45,'Next step: validate with real business data before operational reliance.',22,teal,True)
r.save(ROOT/'presentation/InsightBridge.pptx')
# One-page editable executive summary.
d=Document(); sec=d.sections[0]; sec.top_margin=DI(.62); sec.bottom_margin=DI(.6); sec.left_margin=sec.right_margin=DI(.78)
sec.page_width=DI(8.27); sec.page_height=DI(11.69)
normal=d.styles['Normal']; normal.font.name='Aptos'; normal.font.size=DP(11.5); normal.font.color.rgb=DC.from_string(navy); normal.paragraph_format.space_after=DP(7)
d.core_properties.author='Ray'; d.core_properties.title='InsightBridge Executive Summary'
def para(t,style=None): return d.add_paragraph(t,style)
def heading(t):
    p=para(t); p.paragraph_format.space_before=DP(8); p.paragraph_format.space_after=DP(3)
    run=p.runs[0]; run.bold=True; run.font.size=DP(14); run.font.color.rgb=DC.from_string(teal)
p=para('INSIGHTBRIDGE'); p.runs[0].font.size=DP(12); p.runs[0].bold=True; p.runs[0].font.color.rgb=DC.from_string(teal)
p=para('Turning Data into Business Decisions'); p.runs[0].font.size=DP(25); p.runs[0].bold=True
para('Executive summary  |  Ray  |  Workora Task 07  |  SalesCast Task 04')
heading('Business question'); para(question)
heading('Key findings')
para('• 731 synthetic daily sales records cover 1 Jan 2024 to 31 Dec 2025. The first 675 days built the forecasts; 56 unseen days (6 Nov–31 Dec 2025) tested them.')
para(f'• Holt-Winters had the lowest average absolute miss of ₹{best.mae_rupees:,.2f} per day, compared with ₹{m.loc["Seasonal Naive","mae_rupees"]:,.2f} for the same-weekday baseline.')
para(f'• Its average error was {reduction:.1f}% lower than that baseline. The 28-day moving average missed by ₹{m.loc["28-Day Moving Average","mae_rupees"]:,.2f} per day.')
heading('Recommendation'); para('The retail operations manager should sponsor a proposed four-week real-data pilot. Generate daily forecasts alongside current planning inputs, including product demand, stock availability and supplier lead times. Review average absolute errors weekly against the existing simple baseline.')
heading('How sure are we?'); para(f'The data are synthetic and the test covers just eight weeks. The average absolute percentage difference from actual sales was {best.mape_percent:.2f}%. Future performance may vary. Real inventory outcomes and commercial savings were unmeasured, and aggregate sales forecasts alone cannot determine SKU quantities.')
heading('Next step'); para('Validate the approach with actual business data. At the end of the pilot, review accuracy and operational usefulness with the planning team. Expand only if the forecast consistently improves on the baseline.')
p=para('Source: SalesCast, Workora Task 04  |  github.com/coder-ray-8055/SalesCast'); p.runs[0].font.size=DP(9); p.runs[0].font.color.rgb=DC.from_string(slate)
d.save(ROOT/'reports/executive_summary.docx')
# Editable slide plan uses the completed markdown as the common source.
plan=Document(); plan.core_properties.author='Ray'; plan.add_heading('InsightBridge — Slide plan',0)
for text in (ROOT/'reports/slide_plan.md').read_text(encoding='utf-8-sig').splitlines():
    if text.startswith('| ') and not text.startswith('|---'):
        entries=[x.strip() for x in text.strip('|').split('|')]
        if entries[0]=='Slide and purpose': continue
        plan.add_heading(entries[0],level=2)
        for k,v in zip(['Headline','Evidence / visual','Takeaway','Exclude'],entries[1:]):
            plan.add_paragraph(f'{k}: {v}')
    elif text.startswith('## '): plan.add_heading(text[3:],level=2)
    elif text and not text.startswith('#') and not text.startswith('|'): plan.add_paragraph(text.replace('**',''))
plan.save(ROOT/'reports/slide_plan.docx')

