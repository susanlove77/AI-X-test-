import pymupdf
import os

# pdf_file_path = "chap04/data/과정기반 작물모형을 이용한 웹 기반 밀 지배관리 의사결정 지원 시스템 설계 및 구축.pdf"
pdf_file_path = r"C:\LLM\chap04\data\test1.pdf"
doc = pymupdf.open(pdf_file_path)

full_text = ''

for page in doc:    # 문서 페이지 반복 
    text = page.get_text()  # 페이지 텍스트 추출
    full_text += text 
    pdf_file_name = os.path.basename(pdf_file_path)
    pdf_file_name = os.path.splitext(pdf_file_name)[0] # 확장자 제거

    # txt_file_path =f"chap04/output/{pdf_file_name}.txt"
    txt_file_path = "../output/test1.txt"
    with open(txt_file_path, 'w', encoding='utf-8') as f:
        f.write(full_text)

# 기존 코드 맨 밑에 추가
print("------------------------------")
print("✅ PDF를 텍스트로 변환 완료!")
print(f"저장된 위치: {txt_file_path}")
print("------------------------------")