import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import DataBarRule, CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L

FONT='Aptos Narrow'; BLUE='003AD7'; STEEL='B2D2E5'; INK='1F2A44'; GREY='F3F5F9'; LINE='D5DCE8'
def tint(h,f=0.82):
    r,g,b=(int(h[i:i+2],16) for i in (0,2,4)); return '%02X%02X%02X'%tuple(int(c+(255-c)*f) for c in (r,g,b))
def dark(h):
    r,g,b=(int(h[i:i+2],16) for i in (0,2,4)); return (0.299*r+0.587*g+0.114*b)<150
thin=Side(style='thin',color=LINE); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
def F(**k): return Font(name=FONT,**k)
def fill(c): return PatternFill('solid',fgColor=c)

# order, networks and brand colours exactly as in Juan's model
CO=[('RANSA','00993F',['LINKEDIN','FACEBOOK']),('DHL','FFCC00',['LINKEDIN','FACEBOOK','INSTAGRAM']),
('FEDEX','FF7A09',['LINKEDIN','FACEBOOK','INSTAGRAM']),('DP WORLD','413E97',['LINKEDIN','FACEBOOK','INSTAGRAM*']),
('TRAMARSA','132680',['LINKEDIN','FACEBOOK','INSTAGRAM']),('DINET','57AE2B',['LINKEDIN']),('FARGO','0967B1',['LINKEDIN','FACEBOOK']),
('MAERSK','41B0D4',['LINKEDIN','FACEBOOK','INSTAGRAM']),('TIBA','DA291C',['LINKEDIN']),('OMNI LOGISTICS','C52030',['LINKEDIN']),
('TLI GROUP','00B050',['LINKEDIN','FACEBOOK','INSTAGRAM']),('NEW TRANSPORT','0053A0',['LINKEDIN','FACEBOOK','INSTAGRAM']),
('FORBIS LOGISTICS','0053A0',['LINKEDIN','FACEBOOK','INSTAGRAM']),('SHARF','C52030',['LINKEDIN','FACEBOOK','INSTAGRAM']),
('COSMOS','0053A0',['LINKEDIN','FACEBOOK']),('ADUALINK','00B050',['LINKEDIN'])]
import json, sys, os
# Uso: python tools/excel.py data/benches/AAAA-MM-DD_AAAA-MM-DD.json  -> excels/Bench_RRSS_GT_<dd>-<dd><mes>.xlsx
src=sys.argv[1]; B=json.load(open(src,encoding='utf-8')); bid=os.path.basename(src)[:-5]
WEEK=dt.date.fromisoformat(B['desde'])
WEEK=WEEK-dt.timedelta(days=WEEK.weekday())
FOL={}
for a in B.get('cuentas',[]):
    k=(a['e'],'INSTAGRAM*' if (a['e']=='DP WORLD' and a['r']=='INSTAGRAM') else a['r'])
    if a.get('seg') is not None: FOL[k]=a['seg']
P=[]
for p in B.get('posts',[]):
    d=dt.date.fromisoformat(p['f'])
    P.append((p['e'],p['r'],(d-WEEK).days+14,p.get('t',''),p.get('fmt',''),p.get('url',''),'Sí' if p.get('dest') else ''))
DAYS=['LUN','MAR','MIÉ','JUE','VIE','SÁB / DOM']

wb=Workbook()
BESTSET=set()
PREF=['Dos robots de almacén','Ciao Rome','supervisor SSOMA','4 términos clave','Las mejores innovaciones empiezan','Gemini','Premio','Camiones eléctricos de contenedores','Doom: hay envíos','Papá Noel','Convocatoria: chofer']
def pick(items):
    if len(items)==1: return items[0]
    for p in items:
        if p[6]=='Sí': return p
    for k in PREF:
        for p in items:
            if k in p[3]: return p
    return items[0]
def grid(ws, data, title):
    ws.sheet_view.showGridLines=False; ws.sheet_view.zoomScale=90
    W={'A':2,'B':20,'C':14,'D':30,'E':30,'F':30,'G':30,'H':30,'I':30,'J':13,'K':14}
    for k,v in W.items(): ws.column_dimensions[k].width=v
    ws['B1']='BENCHMARK SEMANAL DE REDES SOCIALES'; ws['B1'].font=F(sz=18,b=True,color=BLUE)
    ws['B2']=title; ws['B2'].font=F(sz=11,color='5A6478')
    ws['B3']='Semana del (lunes):'; ws['B3'].font=F(sz=10,b=True,color=INK)
    ws['C3']=WEEK if data is not None else None; ws['C3'].number_format='dd/mm/yyyy'
    ws['C3'].fill=fill('FFF4C2'); ws['C3'].font=F(sz=10,b=True,color=INK); ws['C3'].border=BOX; ws['C3'].alignment=Alignment(horizontal='center')
    ws['D3']='← Cambia esta fecha y se actualizan los días. En cada día va solo el post más destacado (con su enlace); todos los posts se registran en \'Detalle\' y la frecuencia se cuenta desde ahí.'
    ws['D3'].font=F(sz=9,i=True,color='5A6478')
    hdr=['EMPRESA','RED SOCIAL']+DAYS+['POSTS EN LA SEMANA','SEGUIDORES']
    for i,h in enumerate(hdr):
        c=ws.cell(5,2+i,h); c.fill=fill(BLUE); c.font=F(sz=11,b=True,color=STEEL); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=BOX
    for i in range(6):
        c=ws.cell(6,4+i); c.fill=fill(BLUE); c.border=BOX
        c.value=f'=IF($C$3="","",$C$3+{i})' if i<5 else '=IF($C$3="","",TEXT($C$3+5,"dd/mm")&" – "&TEXT($C$3+6,"dd/mm"))'
        if i<5: c.number_format='dd/mm'
        c.font=F(sz=9,color=STEEL); c.alignment=Alignment(horizontal='center')
    for col in (2,3,10,11):
        ws.cell(6,col).fill=fill(BLUE); ws.cell(6,col).border=BOX
    for col in (2,3,10,11): ws.merge_cells(start_row=5,start_column=col,end_row=6,end_column=col)
    ws.row_dimensions[5].height=30; ws.row_dimensions[6].height=16
    r=7; ref={}
    for name,col,nets in CO:
        ws.merge_cells(start_row=r,start_column=2,end_row=r,end_column=11)
        c=ws.cell(r,2,name); c.fill=fill(col); c.font=F(sz=12,b=True,color='FFFFFF' if dark(col) else INK); c.alignment=Alignment(horizontal='left',vertical='center',indent=1)
        for cc in range(2,12): ws.cell(r,cc).fill=fill(col)
        ws.row_dimensions[r].height=20; r+=1
        t=tint(col,0.85)
        for net in nets:
            ws.cell(r,2,name if net==nets[0] else None)
            lab=net.replace('*','')
            ws.cell(r,3,lab + (' (DP World Perú)' if net=='INSTAGRAM*' else ''))
            for cc in (2,3):
                x=ws.cell(r,cc); x.fill=fill(t); x.font=F(sz=10,b=(cc==2),color=INK); x.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); x.border=BOX
            maxl=1
            for d in range(6):
                x=ws.cell(r,4+d); x.border=BOX; x.alignment=Alignment(vertical='top',wrap_text=True); x.font=F(sz=10,color=INK)
                if data is not None:
                    items=[p for p in data if p[0]==name and p[1]==net.replace('*','')and (p[2]-14==d or (d==5 and p[2]-14>=5))]
                    if items:
                        best=pick(items); BESTSET.add(id(best))
                        extra=len(items)-1
                        x.value=best[3]
                        x.hyperlink=best[5]; x.font=F(sz=10,color=INK)
                        if best[6]=='Sí': x.fill=fill('FFF4C2')
                        maxl=max(maxl,1+len(best[3])//30)
            nm=name.replace('"','""'); nt=net.replace('*','')
            j=ws.cell(r,10,f'=IF($C$3="","",COUNTIFS(Detalle!$C$4:$C$1000,"{nm}",Detalle!$D$4:$D$1000,"{nt}",Detalle!$A$4:$A$1000,">="&$C$3,Detalle!$A$4:$A$1000,"<"&$C$3+7))')
            j.number_format='0'; j.font=F(sz=12,b=True,color=BLUE); j.alignment=Alignment(horizontal='center',vertical='center'); j.border=BOX; j.fill=fill(GREY)
            k=ws.cell(r,11,FOL.get((name,net)) if data is not None else None); k.number_format='#,##0'; k.font=F(sz=10,color=INK); k.alignment=Alignment(horizontal='center',vertical='center'); k.border=BOX
            ws.row_dimensions[r].height=max(30,14*maxl+8)
            ref[(name,net.replace('*',''))]=r
            r+=1
        if len(nets)>1: ws.merge_cells(start_row=r-len(nets),start_column=2,end_row=r-1,end_column=2)
        ws.row_dimensions[r].height=6; r+=1
    ws.conditional_formatting.add(f'J8:J{r}',CellIsRule(operator='equal',formula=['0'],font=Font(color='B0B7C3')))
    ws.freeze_panes='D7'
    ws.page_setup.orientation='landscape'; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.print_title_rows='5:6'; ws.print_area=f'B1:K{r}'
    lg=ws.cell(r+1,2,'Leyenda:'); lg.font=F(sz=9,b=True,color=INK)
    ws.cell(r+1,3).fill=fill('FFF4C2'); ws.cell(r+1,3).border=BOX
    ws.cell(r+1,4,'Post con idea adaptable para GT. Cada celda muestra y enlaza el post más destacado del día; la lista completa está en "Detalle".').font=F(sz=9,color='5A6478')
    return ref


ws=wb.active; MES=['ene','feb','mar','abr','may','jun','jul','ago','set','oct','nov','dic']
fin=WEEK+dt.timedelta(days=6); ws.title=f'Semana {WEEK.day}-{fin.day} {MES[fin.month-1]}'
hasta=dt.date.fromisoformat(B['hasta'])
ref=grid(ws,P,f'Semana del {WEEK.day} al {fin.day} de {MES[fin.month-1]} de {fin.year} · Registro al {hasta.day}/{hasta.month:02d} · Seguidores al {hasta.day}/{hasta.month:02d}')
SW="'"+ws.title+"'"
# Detalle
d=wb.create_sheet('Detalle'); d.sheet_view.showGridLines=False
H=['FECHA','DÍA','EMPRESA','RED SOCIAL','TÍTULO DEL POST','FORMATO','DESTACADO','ENLACE','EN LA SEMANA','NOTA / IDEA PARA GT']
for i,w in enumerate([12,8,18,13,52,14,12,12,13,46]): d.column_dimensions[L(i+1)].width=w
d['A1']='DETALLE DE PUBLICACIONES · una fila por post'; d['A1'].font=F(sz=14,b=True,color=BLUE)
for i,h in enumerate(H):
    c=d.cell(3,1+i,h); c.fill=fill(BLUE); c.font=F(sz=10,b=True,color=STEEL); c.alignment=Alignment(horizontal='center',vertical='center'); c.border=BOX
order={n:i for i,(n,_,_) in enumerate(CO)}; NO=['LINKEDIN','FACEBOOK','INSTAGRAM']
rows=sorted(P,key=lambda p:(order[p[0]],NO.index(p[1]),p[2]))
for i,p in enumerate(rows):
    r=4+i
    vals=[WEEK+dt.timedelta(days=p[2]-14),f'=CHOOSE(WEEKDAY(A{r},2),"Lun","Mar","Mié","Jue","Vie","Sáb","Dom")',p[0],p[1],p[3],p[4] or None,p[6] or 'No','Ver post','Sí' if id(p) in BESTSET else '',None]
    for j,v in enumerate(vals):
        c=d.cell(r,1+j,v); c.font=F(sz=10,color=INK); c.border=BOX; c.alignment=Alignment(vertical='center',wrap_text=(j in (4,9)))
        if i%2: c.fill=fill(GREY)
    d.cell(r,1).number_format='dd/mm/yyyy'
    h=d.cell(r,8); h.hyperlink=p[5]; h.font=F(sz=10,color='0563C1',underline='single')
    if p[6]=='Sí':
        for j in range(10): d.cell(r,1+j).fill=fill('FFF4C2')
last=3+len(rows)
d.auto_filter.ref=f'A3:J{last+60}'; d.freeze_panes='A4'
lists=wb.create_sheet('Listas')
for i,(n,_,_) in enumerate(CO): lists.cell(1+i,1,n)
for i,n in enumerate(NO): lists.cell(1+i,2,n)
for i,n in enumerate(['Imagen','Carrusel','Carrusel PDF','Video','Reel','Encuesta','Texto/enlace','Repost','Artículo']): lists.cell(1+i,3,n)
for i,n in enumerate(['Sí','No']): lists.cell(1+i,4,n)
lists.sheet_state='hidden'
for col,src in (('C',f'Listas!$A$1:$A${len(CO)}'),('D','Listas!$B$1:$B$3'),('F','Listas!$C$1:$C$9'),('G','Listas!$D$1:$D$2'),('I','Listas!$D$1:$D$2')):
    dv=DataValidation(type='list',formula1=src,allow_blank=True); d.add_data_validation(dv); dv.add(f'{col}4:{col}{last+60}')

# Resumen
s=wb.create_sheet('Resumen',0); s.sheet_view.showGridLines=False
for i,w in enumerate([2,20,12,12,12,12,3,14,14,14]): s.column_dimensions[L(i+1)].width=w
s['B1']='RESUMEN DE LA SEMANA'; s['B1'].font=F(sz=18,b=True,color=BLUE)
s['B2']=f'={SW}!B2'; s['B2'].font=F(sz=10,color='5A6478')
k=[('POSTS EN TOTAL',f'=SUM({SW}!J8:J200)'),('EMPRESA MÁS ACTIVA','=INDEX(B8:B23,MATCH(MAX(F8:F23),F8:F23,0))'),('POSTS EN LINKEDIN','=SUM(C8:C23)')]
for i,(t,fm) in enumerate(k):
    c0=2+i*2 if i else 2
for i,(t,fm) in enumerate(k):
    col=[2,4,8][i]
    a=s.cell(4,col,t); a.font=F(sz=9,b=True,color='5A6478')
    b=s.cell(5,col,fm); b.font=F(sz=20,b=True,color=BLUE); b.alignment=Alignment(horizontal='left')
H2=['EMPRESA','LINKEDIN','FACEBOOK','INSTAGRAM','TOTAL POSTS',None,'SEG. LINKEDIN','SEG. FACEBOOK','SEG. INSTAGRAM']
for i,h in enumerate(H2):
    if h is None: continue
    c=s.cell(7,2+i,h); c.fill=fill(BLUE); c.font=F(sz=10,b=True,color=STEEL); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=BOX
s.row_dimensions[7].height=28
for i,(n,col,nets) in enumerate(CO):
    r=8+i
    c=s.cell(r,2,n); c.font=F(sz=10,b=True,color=INK); c.fill=fill(tint(col,0.85)); c.border=BOX
    for j,net in enumerate(NO):
        rr=ref.get((n,net))
        a=s.cell(r,3+j,f'={SW}!J{rr}' if rr else '—'); b=s.cell(r,8+j,f'={SW}!K{rr}' if rr else '—')
        for x in (a,b): x.font=F(sz=10,color=INK); x.alignment=Alignment(horizontal='center'); x.border=BOX
        b.number_format='#,##0'
    t=s.cell(r,6,f'=SUM(C{r}:E{r})'); t.font=F(sz=11,b=True,color=BLUE); t.alignment=Alignment(horizontal='center'); t.border=BOX
s.conditional_formatting.add('F8:F23',DataBarRule(start_type='num',start_value=0,end_type='max',color=STEEL))
s.cell(25,2,'Los datos salen de la hoja de la semana: no hace falta llenar nada aquí. "—" = la empresa no tiene esa red en el benchmark.').font=F(sz=9,i=True,color='5A6478')
s.freeze_panes='C8'; s.page_setup.orientation='landscape'; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0; s.sheet_properties.pageSetUpPr.fitToPage=True


wb.active=0
out=f'excels/Bench_RRSS_GT_{WEEK.day}-{fin.day}{MES[fin.month-1]}.xlsx'
wb.save(out); print(out, len(P),'posts')
