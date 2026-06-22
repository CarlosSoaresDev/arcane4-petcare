from google import genai
from django.shortcuts import get_object_or_404
from .models import  Consulta
from django.conf import settings

def transcribe_recording(id_consulta):
    consulta = get_object_or_404(Consulta, id=id_consulta)
    
    # Inicializa o cliente do novo SDK do Gemini
    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    
    import time
    
    # Faz upload do arquivo usando o gerenciador de arquivos do novo SDK
    audio_file = client.files.upload(file=consulta.video.path)
    
    # Aguarda o arquivo ser processado e ficar ACTIVE na API do Gemini
    while audio_file.state.name == "PROCESSING":
        time.sleep(2)
        audio_file = client.files.get(name=audio_file.name)
        
    if audio_file.state.name == "FAILED":
        raise ValueError("Falha ao processar o arquivo de vídeo no Gemini.")
    
    # Usa o modelo gemini-3.1-flash-lite para transcrever o áudio
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=[
            audio_file,
            "Transcreva este áudio/vídeo palavra por palavra em português, sem adicionar qualquer comentário ou introdução. Apenas o texto falado."
        ]
    )
    
    # Deleta o arquivo temporário usando o novo SDK
    try:
        client.files.delete(name=audio_file.name)
    except Exception:
        pass

    consulta.transcricao = response.text
    consulta.save()
    return 'Ok'

def ocr_and_markdown_file(id_consulta):
    from docling.document_converter import DocumentConverter

    consulta = get_object_or_404(Consulta, id=id_consulta)

    converter = DocumentConverter()
    result = converter.convert(consulta.pdf.path)
    doc = result.document
    texto = doc.export_to_markdown()

    consulta.ocr_pdf = texto
    consulta.save()
    return 'Ok'

from .agent import SummaryAgent, ExamAnalysisAgent, AssistantAgent
def summary_and_exam_analysis(id_consulta):
    consulta = get_object_or_404(Consulta, id=id_consulta)

    summary_agent = SummaryAgent()
    resumo = summary_agent.run(consulta.transcricao)
    consulta.resumo = resumo.summaries

    exam_analysis_agent = ExamAnalysisAgent()
    analise_exames = exam_analysis_agent.run(consulta.ocr_pdf)

    consulta.analise_exames = analise_exames.analyses
    consulta.save()
    return 'Ok'


def rag_documentos(id_consulta):
    consulta = get_object_or_404(Consulta, id=id_consulta)
    AssistantAgent.knowledge.insert(
        name=consulta.video.name,
        text_content=consulta.transcricao,
        metadata={
            "paciente_id": consulta.cliente.id,
            "name": consulta.video.name,
            "tipo": "video",
        },
    )

    AssistantAgent.knowledge.insert(
        name=consulta.pdf.name,
        text_content=consulta.ocr_pdf,
        metadata={
            "paciente_id": consulta.cliente.id,
            "name": consulta.pdf.name,
        },
    )