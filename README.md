\# DevOps Log Analyzer



Python ile geliştirdiğim basit bir log analiz aracıdır. Bir log dosyasını okuyarak INFO, WARNING ve ERROR kayıtlarını sayar. Ayrıca en sık karşılaşılan hatayı bulur.



\## Proje Yapısı



```text

devops-log-analyzer/

│

├── logs/

│   └── app.log

│

├── src/

│   └── log\_analyzer.py

│

├── README.md

└── .gitignore

```



\## Kullanılan Teknolojiler



\- Python

\- Git

\- GitHub



\## Nasıl Çalıştırılır?



Projeyi bilgisayarınıza indirdikten sonra ana klasörde aşağıdaki komutu çalıştırabilirsiniz:



```bash

python src/log\_analyzer.py

```



\## Örnek Çıktı



```text

===== LOG ANALYSIS =====

Total log entries: 8



Log Levels:

INFO: 4

ERROR: 3

WARNING: 1



Most Common Error:

Database connection failed

```



\## Neler Öğrendim?



\- Git ile versiyon kontrolü

\- Branch oluşturma ve kullanma

\- Commit ve push işlemleri

\- Pull Request açma ve merge etme

\- Python ile dosya okuma ve log analizi

