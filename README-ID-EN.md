# OpenHands — Easy-to-Understand Guide / Panduan yang Mudah Dipahami

## English

### What is OpenHands?

OpenHands is an open-source platform for AI software-development agents. You describe a programming task in plain language, and the agent can explore a codebase, edit files, run terminal commands, run tests, and browse the web to gather information. It is useful for fixing bugs, adding small features, refactoring, and understanding unfamiliar code. Always review the changes before using them, just as you would review work from any contributor.

### What you need

- Docker, to run OpenHands locally in a container.
- An API key or access to a supported large language model (LLM), or a local model setup supported by OpenHands.
- A project folder or repository you want the agent to work on. Use a copy or a version-controlled project so changes are easy to review and undo.

### How to use it

1. Start OpenHands locally with Docker, following the current installation instructions in the project documentation, then open the local web interface in your browser (by default at `http://localhost:3000`).
2. Connect your chosen model in the settings by entering its API key or local model details.
3. Start a new conversation, select or connect your project, and describe the task clearly: the goal, the files involved, any constraints, and how success should be checked (for example, which tests must pass).
4. Watch the agent work: it reads files, proposes edits, and runs commands step by step. Answer its questions and correct it if it heads in the wrong direction.
5. Review the final diff and test results carefully before committing or deploying anything.

### Tips for good tasks

- Give one clear task at a time instead of a long wish list.
- Mention how to run the tests so the agent can verify its own work.
- Keep secrets out of the project files the agent can read.
- Treat the agent's output as a draft: read the code before you trust it.

---

## Bahasa Indonesia

### Apa itu OpenHands?

OpenHands adalah platform open source untuk AI agent pengembang perangkat lunak. Anda menjelaskan tugas pemrograman dengan bahasa biasa, lalu agent dapat menelusuri kode, mengubah file, menjalankan perintah terminal, menjalankan pengujian, dan menelusuri web untuk mencari informasi. Alat ini berguna untuk memperbaiki bug, menambah fitur kecil, melakukan refactor, dan memahami kode yang belum dikenal. Selalu tinjau perubahan sebelum dipakai, sama seperti meninjau hasil kerja kontributor lain.

### Yang dibutuhkan

- Docker, untuk menjalankan OpenHands secara lokal dalam container.
- API key atau akses ke model bahasa besar (LLM) yang didukung, atau penyiapan model lokal yang didukung OpenHands.
- Folder proyek atau repositori yang ingin dikerjakan agent. Gunakan salinan atau proyek dengan version control agar perubahan mudah ditinjau dan dibatalkan.

### Cara memakai

1. Jalankan OpenHands secara lokal dengan Docker mengikuti petunjuk instalasi terbaru di dokumentasi proyek, lalu buka antarmuka web lokalnya di browser (secara bawaan di `http://localhost:3000`).
2. Hubungkan model pilihan Anda di pengaturan dengan memasukkan API key atau detail model lokalnya.
3. Mulai percakapan baru, pilih atau hubungkan proyek Anda, lalu jelaskan tugasnya dengan jelas: tujuannya, file yang terlibat, batasannya, dan cara memeriksa keberhasilannya (misalnya pengujian mana yang harus lulus).
4. Perhatikan agent bekerja: ia membaca file, mengusulkan perubahan, dan menjalankan perintah langkah demi langkah. Jawab pertanyaannya dan koreksi bila arahnya keliru.
5. Tinjau diff akhir dan hasil pengujian dengan cermat sebelum commit atau deploy apa pun.

### Tips agar tugas berhasil

- Berikan satu tugas yang jelas dalam satu waktu, bukan daftar keinginan yang panjang.
- Sebutkan cara menjalankan pengujian agar agent dapat memeriksa hasil kerjanya sendiri.
- Jauhkan rahasia (secret) dari file proyek yang dapat dibaca agent.
- Anggap keluaran agent sebagai draf: baca kodenya sebelum mempercayainya.
