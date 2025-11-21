import pdfplumber

pdf_path = r'C:\Users\Hype AMD\Music\bytefest-sampedia\30_C_2_Liesky Anggita_ perbaikan RA.pdf'

try:
    with pdfplumber.open(pdf_path) as pdf:
        print(f'Total pages: {len(pdf.pages)}\n')
        for i, page in enumerate(pdf.pages):
            print(f'--- PAGE {i+1} ---')
            text = page.extract_text()
            if text:
                print(text)
            else:
                print('[No text found on this page]')
            print('\n' + '='*80 + '\n')
except Exception as e:
    print(f'Error: {e}')
