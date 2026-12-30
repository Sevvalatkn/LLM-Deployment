# LLM Deployment — AWS EC2

**Geliştirici:** Şevval Atakan  
**Üniversite:** Türk Hava Kurumu Üniversitesi  
**Ders:** YZO 205 — Operasyonel Yapay Zekâ

## Proje Amacı
Qwen büyük dil modelini kullanarak Türkçe sohbet uygulaması geliştirmek ve Docker ile AWS EC2 üzerinde yayınlamak.

## Kullanılan Teknolojiler
- Python
- Streamlit
- Hugging Face
- Qwen 2.5 1.5B Instruct GGUF (Q4_K_M)
- llama-cpp-python
- Docker ve Docker Hub
- AWS EC2
- Apache HTTP Server

## Proje Özellikleri
- Türkçe soru-cevap arayüzü
- CPU üzerinde model çalıştırma
- Sohbet geçmişi
- Yanıt süresi ölçümü
- Docker ile konteyner yönetimi
- AWS üzerinde bulut dağıtımı

## Sistem Mimarisi
Tarayıcı → Apache → Docker → Streamlit → Qwen GGUF

## Proje Dosyaları
- app.py: Sohbet uygulamasının kaynak kodu
- Dockerfile: Docker imajı yapılandırması
- requirements.txt: Python bağımlılıkları
- PDF: Proje raporu

## Docker Hub
https://hub.docker.com/r/sevvalllm26/llm-odev

## Uygulamayı Çalıştırma

```bash
docker pull sevvalllm26/llm-odev:gguf
docker run --rm -p 127.0.0.1:7860:7860 sevvalllm26/llm-odev:gguf
```

Yerel erişim: http://localhost:7860

## Test Sonuçları
Proje raporunda 2,7–11,6 saniye arasında yanıt süreleri ölçülmüştür. Model zaman zaman hatalı cevaplar üretebilir.

## Proje Durumu
Uygulama AWS EC2 üzerinde yayınlanmıştır. Canlı erişim sunucunun çalışma durumuna bağlıdır. GitHub'a eklenen kaynak kodlar yeniden derlenerek henüz test edilmemiştir.
