# LLM-Deployment
Büyük dil modelinin Ollama, Docker ve AWS EC2 kullanılarak kurulumu ve bulut ortamında dağıtılması.
# LLM Deployment --- AWS EC2

**Geliştirici:** Şevval Atakan\
**Ders:** YZO 205 --- Operasyonel Yapay Zekâ\
**Üniversite:** Türk Hava Kurumu Üniversitesi

## Proje amacı

Hugging Face üzerinden edinilen bir büyük dil modelini Docker ile
paketleyerek AWS EC2 üzerinde web tabanlı Türkçe sohbet uygulaması
olarak yayınlamak.

## Kullanılan teknolojiler

-   Python, Streamlit, llama-cpp-python
-   Qwen/Qwen2.5-1.5B-Instruct-GGUF (Q4_K_M)
-   Docker ve Docker Hub
-   AWS EC2 ve Apache HTTP Server

## Sistem mimarisi

Tarayıcı → Apache (HTTP 80) → Docker konteyneri → Streamlit → Qwen GGUF
modeli

## Dağıtım süreci

1.  Hugging Face modelinin uygulamaya entegrasyonu.
2.  Docker imajının oluşturulması ve Docker Hub'a yüklenmesi.
3.  İmajın AWS EC2 üzerinde konteyner olarak çalıştırılması.
4.  Apache ters vekil yapılandırmasıyla port 80 üzerinden erişim
    sağlanması.
5.  `unless-stopped` yeniden başlatma politikasının tanımlanması.

## Docker imajı

`sevvalllm26/llm-odev:gguf`

## Karşılaşılan sorunlar ve çözümler

-   Yetersiz bellek: Sunucu belleği 1 GB'dan 4 GB'a yükseltildi.
-   Yavaş yanıtlar: GGUF formatına geçildi.
-   HTTP 503 hatası: Konteyner yeniden çalıştırıldı.

## Test sonuçları ve sınırlamalar

Proje raporunda son testlerde 2,7--11,6 saniye arasında yanıt süreleri
ölçüldüğü belirtilmiştir. Model zaman zaman hatalı veya anlatım
açısından kusurlu cevaplar verebilir. Sesli giriş ve sesli yanıt
özellikleri eklenmemiştir.

## Proje durumu

Bu depo proje dokümantasyonunu içerir. Kaynak kodlar ve ayrıntılı
kurulum komutları henüz bu README kapsamında doğrulanmamıştır. Canlı
demo erişimi sunucunun çalışmasına bağlıdır.

## Güvenlik

AWS erişim anahtarları, PEM dosyaları, parolalar ve tokenlar depoda
paylaşılmaz.
