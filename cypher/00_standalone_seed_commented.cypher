// ============================================================================
// Study Path Planner - Annotated Standalone Seed Cypher (109 courses, 9 topics)
// Includes ESCO skill metadata, prerequisite comments, COVERS and teaching links
// ============================================================================

// --- COURSES ---
MERGE (c:Course {code: 'EF234101'}) SET c.name = 'Dasar Pemrograman', c.credits = 4, c.semester = 1, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234102'}) SET c.name = 'Sistem Digital', c.credits = 3, c.semester = 1, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234103'}) SET c.name = 'Aljabar Linier', c.credits = 3, c.semester = 1, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234104'}) SET c.name = 'Sistem Basis Data', c.credits = 4, c.semester = 1, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'SM234101'}) SET c.name = 'Kalkulus 1', c.credits = 3, c.semester = 1, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EE234101'}) SET c.name = 'Pengantar Teknologi Elektro dan Informatika Cerdas', c.credits = 2, c.semester = 2, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234201'}) SET c.name = 'Struktur Data', c.credits = 4, c.semester = 2, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234202'}) SET c.name = 'Sistem Operasi', c.credits = 4, c.semester = 2, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234203'}) SET c.name = 'Organisasi Komputer', c.credits = 3, c.semester = 2, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234204'}) SET c.name = 'Komputasi Numerik', c.credits = 3, c.semester = 2, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'SM234201'}) SET c.name = 'Kalkulus 2', c.credits = 3, c.semester = 2, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234301'}) SET c.name = 'Pemrograman Web', c.credits = 3, c.semester = 3, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234302'}) SET c.name = 'Pemrograman Berorientasi Objek', c.credits = 3, c.semester = 3, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234303'}) SET c.name = 'Jaringan Komputer', c.credits = 4, c.semester = 3, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234304'}) SET c.name = 'Teori Graf', c.credits = 3, c.semester = 3, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234305'}) SET c.name = 'Matematika Diskrit', c.credits = 3, c.semester = 3, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234307'}) SET c.name = 'Konsep Pengembangan Perangkat Lunak', c.credits = 2, c.semester = 3, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EK234201'}) SET c.name = 'Konsep Kecerdasan Artifisial', c.credits = 3, c.semester = 3, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234401'}) SET c.name = 'Pemrograman Jaringan', c.credits = 3, c.semester = 4, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234402'}) SET c.name = 'Probabilitas dan Statistik', c.credits = 3, c.semester = 4, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234403'}) SET c.name = 'Otomata', c.credits = 2, c.semester = 4, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234404'}) SET c.name = 'Manajemen Basis Data', c.credits = 3, c.semester = 4, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234405'}) SET c.name = 'Perancangan dan Analisis Algoritma', c.credits = 3, c.semester = 4, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234406'}) SET c.name = 'Pembelajaran Mesin', c.credits = 3, c.semester = 4, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'ER234301'}) SET c.name = 'Perancangan Perangkat Lunak', c.credits = 3, c.semester = 4, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234501'}) SET c.name = 'Pemrograman Berbasis Kerangka Kerja', c.credits = 3, c.semester = 5, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234502'}) SET c.name = 'Keamanan Informasi', c.credits = 3, c.semester = 5, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234503'}) SET c.name = 'Pemodelan dan Simulasi', c.credits = 3, c.semester = 5, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234504'}) SET c.name = 'Grafika Komputer', c.credits = 3, c.semester = 5, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234505'}) SET c.name = 'Rekayasa Sistem Berbasis Pengetahuan', c.credits = 3, c.semester = 5, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234506'}) SET c.name = 'Teknologi Antar Jaringan', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234507'}) SET c.name = 'Jaringan Nirkabel', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234508'}) SET c.name = 'Sistem Terdistribusi', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234509'}) SET c.name = 'Pemrograman Kompetitif', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234510'}) SET c.name = 'Riset Operasi', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234511'}) SET c.name = 'Teknik Pengembangan Gim', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234512'}) SET c.name = 'Manajemen Proyek Perangkat Lunak', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234513'}) SET c.name = 'Sistem Perusahaan', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234514'}) SET c.name = 'Tata Kelola Teknologi Informasi', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234515'}) SET c.name = 'Rekayasa Kebutuhan', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234517'}) SET c.name = 'Pengolahan Citra dan Visi Komputer', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234518'}) SET c.name = 'Penambangan Data', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234519'}) SET c.name = 'Pengantar Sistem Cerdas (Pengayaan)', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234520'}) SET c.name = 'Pengantar Pengembangan Gim (Pengayaan)', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234521'}) SET c.name = 'Pengantar Teknologi Basis Data (Pengayaan)', c.credits = 3, c.semester = 5, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234601'}) SET c.name = 'Pemrograman Perangkat Bergerak', c.credits = 3, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234602'}) SET c.name = 'Interaksi Manusia dan Komputer', c.credits = 3, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234603'}) SET c.name = 'Kerja Praktik', c.credits = 4, c.semester = 6, c.type = 'core', c.min_semester = 4, c.min_credits = 0;
MERGE (c:Course {code: 'EF234604'}) SET c.name = 'Komputasi Bergerak', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234605'}) SET c.name = 'Proyek Puncak', c.credits = 3, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234606'}) SET c.name = 'Keamanan Jaringan', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234607'}) SET c.name = 'Keamanan Aplikasi', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234608'}) SET c.name = 'Pemrograman Berbasis Antarmuka', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234609'}) SET c.name = 'Simulasi Sistem Dinamis', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234610'}) SET c.name = 'Simulasi Berbasis Agen', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234611'}) SET c.name = 'Teknik Peramalan', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234612'}) SET c.name = 'Animasi Komputer dan Pemodelan 3D', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234613'}) SET c.name = 'Gim Edukasi dan Simulasi', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234614'}) SET c.name = 'Desain Pengalaman Pengguna', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234615'}) SET c.name = 'Audit Sistem', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234616'}) SET c.name = 'Basis Data Terdistribusi', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234617'}) SET c.name = 'Sistem Informasi Geografis', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234618'}) SET c.name = 'Mesin Gim', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234619'}) SET c.name = 'Pemelajaran Mendalam', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234620'}) SET c.name = 'Pengantar Proses Penambangan (Pengayaan)', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234621'}) SET c.name = 'Pengantar Logika dan Pemrograman (Pengayaan)', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234625'}) SET c.name = 'Komputasi Pervasif dan Jaringan Sensor', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EK234501'}) SET c.name = 'Penambangan Teks', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'ER234402'}) SET c.name = 'Konstruksi Perangkat Lunak', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'ER234503'}) SET c.name = 'Kualitas Perangkat Lunak', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234901'}) SET c.name = 'Agama Islam', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234902'}) SET c.name = 'Agama Kristen', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234903'}) SET c.name = 'Agama Katolik', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234904'}) SET c.name = 'Agama Hindu', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234905'}) SET c.name = 'Agama Buddha', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234906'}) SET c.name = 'Agama Khonghucu', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234913'}) SET c.name = 'Kewarganegaraan', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234914'}) SET c.name = 'Bahasa Inggris', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234915'}) SET c.name = 'Kewirausahaan Berbasis Teknologi', c.credits = 2, c.semester = 6, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234917'}) SET c.name = 'Kuliah Kerja Nyata Tematik (Pengayaan)', c.credits = 3, c.semester = 6, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234701'}) SET c.name = 'Etika Profesi', c.credits = 2, c.semester = 7, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234702'}) SET c.name = 'Proposal Tugas Akhir', c.credits = 2, c.semester = 7, c.type = 'core', c.min_semester = 0, c.min_credits = 120;
MERGE (c:Course {code: 'EF234703'}) SET c.name = 'Teknologi IoT', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234704'}) SET c.name = 'Komputasi Awan', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234705'}) SET c.name = 'Forensik Digital', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234706'}) SET c.name = 'Pemrograman Pengolahan Sinyal', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234707'}) SET c.name = 'Pemrograman Data Sains Terapan', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234708'}) SET c.name = 'Analisis Data Multivariat', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234709'}) SET c.name = 'Simulasi Berorientasi Objek', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234710'}) SET c.name = 'Gim Cerdas', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234711'}) SET c.name = 'Realitas X', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234712'}) SET c.name = 'Data Besar', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234713'}) SET c.name = 'Komputasi Kuantum', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234714'}) SET c.name = 'T.K. Algoritma dan Pemrograman', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234715'}) SET c.name = 'T.K. Teknologi Jaringan dan Keamanan Siber Cerdas', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234716'}) SET c.name = 'T.K. Grafika, Interaksi, Gim, dan Analitik', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234717'}) SET c.name = 'T.K. Komputasi Berbasis Jaringan', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234718'}) SET c.name = 'T.K. Komputasi Cerdas dan Visi', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234719'}) SET c.name = 'T.K. Manajemen Cerdas Informasi', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234720'}) SET c.name = 'T.K. Pemodelan dan Komputasi Terapan', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234721'}) SET c.name = 'T.K. Rekayasa Perangkat Lunak', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234722'}) SET c.name = 'Magang', c.credits = 6, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234726'}) SET c.name = 'Robotika', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'ER234403'}) SET c.name = 'Arsitektur Perangkat Lunak', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'ER234505'}) SET c.name = 'Evolusi Perangkat Lunak', c.credits = 3, c.semester = 7, c.type = 'elective', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234911'}) SET c.name = 'Pancasila', c.credits = 2, c.semester = 7, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234912'}) SET c.name = 'Bahasa Indonesia', c.credits = 2, c.semester = 7, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'UG234916'}) SET c.name = 'Aplikasi Teknologi & Transformasi Digital', c.credits = 3, c.semester = 7, c.type = 'core', c.min_semester = 0, c.min_credits = 0;
MERGE (c:Course {code: 'EF234801'}) SET c.name = 'Tugas Akhir', c.credits = 5, c.semester = 8, c.type = 'core', c.min_semester = 0, c.min_credits = 0;

// --- TOPICS ---
MERGE (t:Topic {id: 'NETICS'}) SET t.name = 'Teknologi Jaringan dan Keamanan Siber Cerdas (NETICS/AJK)';
MERGE (t:Topic {id: 'NCC'}) SET t.name = 'Komputasi Berbasis Jaringan (NCC/KBJ)';
MERGE (t:Topic {id: 'AP'}) SET t.name = 'Algoritma dan Pemrograman (AP)';
MERGE (t:Topic {id: 'IIM'}) SET t.name = 'Manajemen Cerdas Informasi (IIM/MCI)';
MERGE (t:Topic {id: 'SE'}) SET t.name = 'Rekayasa Perangkat Lunak (SE/RPL)';
MERGE (t:Topic {id: 'ICV'}) SET t.name = 'Komputasi Cerdas dan Visi (ICV/KCV)';
MERGE (t:Topic {id: 'AMC'}) SET t.name = 'Pemodelan dan Komputasi Terapan (AMC/PKT)';
MERGE (t:Topic {id: 'GIGA'}) SET t.name = 'Grafika, Interaksi, Gim, dan Analitik (GIGA)';
MERGE (t:Topic {id: 'GENERAL'}) SET t.name = 'General and Non-Lab';

// --- SKILLS & PART_OF TOPICS ---
MERGE (k:Skill {id: 'SK01'}) SET k.name = 'python_programming', k.pref_label = 'Python (computer programming)', k.alt_labels = 'Python3000; Python prog; Python2; Python 3k; Py3K', k.esco_uri = 'http://data.europa.eu/esco/skill/ccd0a1d9-afda-43d9-b901-96344886e14d';
MATCH (k:Skill {id: 'SK01'}), (t:Topic {id: 'AP'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK02'}) SET k.name = 'data_structures_and_algorithms', k.pref_label = 'algorithms', k.alt_labels = 'formulae; formulas; algorithmic; algorithm', k.esco_uri = 'http://data.europa.eu/esco/skill/54924a2c-daca-40d3-9716-4b38ceb04f38';
MATCH (k:Skill {id: 'SK02'}), (t:Topic {id: 'AP'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK03'}) SET k.name = 'linear_algebra', k.pref_label = 'algebra', k.alt_labels = 'the study of mathematical symbols; the study of mathematical symbols and their manipulation', k.esco_uri = 'http://data.europa.eu/esco/skill/55e910e4-736d-44cf-bfa9-b15adc5d91d2';
MATCH (k:Skill {id: 'SK03'}), (t:Topic {id: 'AMC'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK04'}) SET k.name = 'probability_and_statistics', k.pref_label = 'statistics', k.alt_labels = 'use of statistics in performance of work; data analysis; data; stats; use of data', k.esco_uri = 'http://data.europa.eu/esco/skill/7ee4c2ea-b349-4bd2-81a3-ec31475d4833';
MATCH (k:Skill {id: 'SK04'}), (t:Topic {id: 'AMC'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK05'}) SET k.name = 'sql_and_database_design', k.pref_label = 'SQL', k.alt_labels = 'Informix 4GL/SQL; SEQUEL; Subquery', k.esco_uri = 'http://data.europa.eu/esco/skill/598de5b0-5b58-4ea7-8058-a4bc4d18c742';
MATCH (k:Skill {id: 'SK05'}), (t:Topic {id: 'IIM'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK06'}) SET k.name = 'machine_learning', k.pref_label = 'machine learning', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/3a2d5b45-56e4-4f5a-a55a-4a4a65afdc43';
MATCH (k:Skill {id: 'SK06'}), (t:Topic {id: 'ICV'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK07'}) SET k.name = 'deep_learning', k.pref_label = 'deep learning', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/ecc4552a-92c5-4222-b18d-faf5ac841080';
MATCH (k:Skill {id: 'SK07'}), (t:Topic {id: 'ICV'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK08'}) SET k.name = 'data_mining_and_analytics', k.pref_label = 'data mining', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/25f0ea33-b4a2-4f31-b7b4-7d20e827b180';
MATCH (k:Skill {id: 'SK08'}), (t:Topic {id: 'ICV'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK09'}) SET k.name = 'big_data_processing', k.pref_label = 'analyse big data', k.alt_labels = 'investigate big data; test big data; analysing big data; scrutinise big data; search big data', k.esco_uri = 'http://data.europa.eu/esco/skill/47a49cd6-097d-457a-9f7b-c290c14930d5';
MATCH (k:Skill {id: 'SK09'}), (t:Topic {id: 'IIM'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK10'}) SET k.name = 'knowledge_representation', k.pref_label = 'principles of artificial intelligence', k.alt_labels = 'principles of AI', k.esco_uri = 'http://data.europa.eu/esco/skill/e465a154-93f7-4973-9ce1-31659fe16dd2';
MATCH (k:Skill {id: 'SK10'}), (t:Topic {id: 'ICV'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK11'}) SET k.name = 'computer_networking', k.pref_label = 'design computer network', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/2164e860-7f20-48bc-b98c-5d9f8a561550';
MATCH (k:Skill {id: 'SK11'}), (t:Topic {id: 'NETICS'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK12'}) SET k.name = 'operating_systems_security', k.pref_label = 'operating systems', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/f9a6f35b-01a7-40c9-8b61-b6ee46f97272';
MATCH (k:Skill {id: 'SK12'}), (t:Topic {id: 'NETICS'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK13'}) SET k.name = 'information_security_management', k.pref_label = 'cyber security', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/8088750d-8388-4170-a76f-48354c469c44';
MATCH (k:Skill {id: 'SK13'}), (t:Topic {id: 'NETICS'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK14'}) SET k.name = 'network_security', k.pref_label = 'ICT network security risks', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/2ddb1226-1117-4eb4-ae65-3a2f5a5a3c80';
MATCH (k:Skill {id: 'SK14'}), (t:Topic {id: 'NETICS'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK15'}) SET k.name = 'application_security', k.pref_label = 'web application security threats', k.alt_labels = 'open web application security project; OWASP', k.esco_uri = 'http://data.europa.eu/esco/skill/902fb91c-3113-4004-9b4f-79aa86b638b7';
MATCH (k:Skill {id: 'SK15'}), (t:Topic {id: 'NETICS'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK16'}) SET k.name = 'digital_forensics', k.pref_label = 'computer forensics', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/118a9b27-1c5a-4214-b685-1a4d9e6365ea';
MATCH (k:Skill {id: 'SK16'}), (t:Topic {id: 'NCC'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK17'}) SET k.name = 'web_frontend_development', k.pref_label = 'use markup languages', k.alt_labels = 'use HTML; use XHTML; use mark-up languages', k.esco_uri = 'http://data.europa.eu/esco/skill/0af062de-eb43-41e9-9b96-249e2cd22d26';
MATCH (k:Skill {id: 'SK17'}), (t:Topic {id: 'AP'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK18'}) SET k.name = 'web_backend_frameworks', k.pref_label = 'web programming', k.alt_labels = 'markup programming', k.esco_uri = 'http://data.europa.eu/esco/skill/69bbd53f-fbb0-4476-b4b2-ef7844464e28';
MATCH (k:Skill {id: 'SK18'}), (t:Topic {id: 'AP'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK19'}) SET k.name = 'object_oriented_design', k.pref_label = 'use object-oriented programming', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/5b9cde20-f1b9-4adc-bfb3-dbf70b14138d';
MATCH (k:Skill {id: 'SK19'}), (t:Topic {id: 'AP'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK20'}) SET k.name = 'software_architecture_and_testing', k.pref_label = 'software architecture models', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/2450c3b3-e78e-435b-b84d-e05d984e71dc';
MATCH (k:Skill {id: 'SK20'}), (t:Topic {id: 'SE'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK21'}) SET k.name = 'ui_ux_design', k.pref_label = 'usability engineering', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/95ee5e38-5c1e-4cd2-a21d-6921390025a9';
MATCH (k:Skill {id: 'SK21'}), (t:Topic {id: 'GIGA'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK22'}) SET k.name = 'c_programming', k.pref_label = 'C++', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/b633eb55-8f1f-4ae6-ab4c-2022ffe2cb7f';
MATCH (k:Skill {id: 'SK22'}), (t:Topic {id: 'AP'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK23'}) SET k.name = 'cloud_computing', k.pref_label = 'cloud technologies', k.alt_labels = 'cloud computing', k.esco_uri = 'http://data.europa.eu/esco/skill/bd14968e-e409-45af-b362-3495ed7b10e0';
MATCH (k:Skill {id: 'SK23'}), (t:Topic {id: 'NCC'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK24'}) SET k.name = 'mobile_application_development', k.pref_label = 'mobile device software frameworks', k.alt_labels = 'android software frameworks; windows phone software frameworks; mobile phone software frameworks; iOS software frameworks', k.esco_uri = 'http://data.europa.eu/esco/skill/b8c01891-e3df-4a4b-948d-95b45e1788f5';
MATCH (k:Skill {id: 'SK24'}), (t:Topic {id: 'AP'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK25'}) SET k.name = 'computer_vision', k.pref_label = 'computer vision', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/7b0d5000-00da-4864-b776-6de49a87a669';
MATCH (k:Skill {id: 'SK25'}), (t:Topic {id: 'ICV'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK26'}) SET k.name = 'natural_language_processing', k.pref_label = 'natural language processing', k.alt_labels = 'NLP', k.esco_uri = 'http://data.europa.eu/esco/skill/fff0e2cd-d0bd-4b02-9daf-158b79d9688a';
MATCH (k:Skill {id: 'SK26'}), (t:Topic {id: 'ICV'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK27'}) SET k.name = 'computer_graphics_and_3d', k.pref_label = '3D modelling', k.alt_labels = '3D rendering; 3D designing; three-dimensional modelling; 3D graphics; 3D representation', k.esco_uri = 'http://data.europa.eu/esco/skill/97965983-0da4-4902-9daf-d5cd2693ef73';
MATCH (k:Skill {id: 'SK27'}), (t:Topic {id: 'GIGA'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK28'}) SET k.name = 'game_development', k.pref_label = 'digital game creation systems', k.alt_labels = '3D engine; game engine; videogame engine; game middleware; video game engine', k.esco_uri = 'http://data.europa.eu/esco/skill/966f2fd3-3de6-42da-b87c-da924c6d7960';
MATCH (k:Skill {id: 'SK28'}), (t:Topic {id: 'GIGA'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK29'}) SET k.name = 'internet_of_things', k.pref_label = 'Internet of Things', k.alt_labels = 'Pervasive systems; Ubiquitous computing; smart devices; Information appliances; IoT', k.esco_uri = 'http://data.europa.eu/esco/skill/f049d050-12da-4e40-813a-2b5eb6df6b51';
MATCH (k:Skill {id: 'SK29'}), (t:Topic {id: 'NETICS'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK30'}) SET k.name = 'software_testing_and_qa', k.pref_label = 'provide software testing documentation', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/78a74fd1-efc6-49dc-adb1-1b0fbe35c22c';
MATCH (k:Skill {id: 'SK30'}), (t:Topic {id: 'SE'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK31'}) SET k.name = 'requirements_engineering', k.pref_label = 'analyse software specifications', k.alt_labels = 'analyse software or system specifications', k.esco_uri = 'http://data.europa.eu/esco/skill/f28617ad-afdd-4041-814c-216153a38998';
MATCH (k:Skill {id: 'SK31'}), (t:Topic {id: 'SE'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK32'}) SET k.name = 'simulation_and_modeling', k.pref_label = 'computer simulation', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/0823ccef-813f-4f22-afef-ac0d68615e8f';
MATCH (k:Skill {id: 'SK32'}), (t:Topic {id: 'AMC'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK33'}) SET k.name = 'distributed_systems', k.pref_label = 'distributed computing', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/897b393f-e7e0-4248-a40d-d77119694e83';
MATCH (k:Skill {id: 'SK33'}), (t:Topic {id: 'NCC'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK34'}) SET k.name = 'it_governance_and_audit', k.pref_label = 'control objectives for information and related technology', k.alt_labels = 'COBIT', k.esco_uri = 'http://data.europa.eu/esco/skill/9bb7a97a-1a16-431e-8ea6-ad0f9f59aa0a';
MATCH (k:Skill {id: 'SK34'}), (t:Topic {id: 'IIM'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK35'}) SET k.name = 'devops_and_ci_cd', k.pref_label = 'DevOps', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/f0de4973-0a70-4644-8fd4-3a97080476f4';
MATCH (k:Skill {id: 'SK35'}), (t:Topic {id: 'SE'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK36'}) SET k.name = 'professional_communication', k.pref_label = 'communication', k.alt_labels = 'correspondence; interaction; communicating; conversation', k.esco_uri = 'http://data.europa.eu/esco/skill/15d76317-c71a-4fa2-aadc-2ecc34e627b7';
MATCH (k:Skill {id: 'SK36'}), (t:Topic {id: 'GENERAL'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK37'}) SET k.name = 'professional_ethics', k.pref_label = 'adhere to organisational code of ethics', k.alt_labels = 'adhere to organizational codes of ethics; comply with organisational code of ethics; adhere to organisational codes of ethics; adhere to national and European professional code of ethics; comply with organizational code of ethics', k.esco_uri = 'http://data.europa.eu/esco/skill/d2564da5-c21f-4c02-8887-c78a001bb183';
MATCH (k:Skill {id: 'SK37'}), (t:Topic {id: 'GENERAL'}) MERGE (k)-[:PART_OF]->(t);
MERGE (k:Skill {id: 'SK38'}) SET k.name = 'project_management', k.pref_label = 'ICT project management', k.alt_labels = '', k.esco_uri = 'http://data.europa.eu/esco/skill/94dd823c-148e-4614-a6e8-99249b16357d';
MATCH (k:Skill {id: 'SK38'}), (t:Topic {id: 'SE'}) MERGE (k)-[:PART_OF]->(t);

// --- PROFESSIONS ---
MERGE (j:Profession {id: 'PROF_DS'}) SET j.name = 'Data Scientist', j.esco_code = '2511.1';
MERGE (j:Profession {id: 'PROF_CS'}) SET j.name = 'Cybersecurity Analyst', j.esco_code = '2529.1';
MERGE (j:Profession {id: 'PROF_WD'}) SET j.name = 'Web Developer', j.esco_code = '2513.1';
MERGE (j:Profession {id: 'PROF_AI'}) SET j.name = 'AI & Computer Vision Engineer', j.esco_code = '2512.4';
MERGE (j:Profession {id: 'PROF_NC'}) SET j.name = 'Network & Distributed Systems Engineer', j.esco_code = '2523.1';
MERGE (j:Profession {id: 'PROF_ME'}) SET j.name = 'Mobile Application Developer', j.esco_code = '2512.2';
MERGE (j:Profession {id: 'PROF_IT'}) SET j.name = 'IT Governance & Systems Auditor', j.esco_code = '2511.3';
MERGE (j:Profession {id: 'PROF_SM'}) SET j.name = 'Simulation & Modeling Engineer', j.esco_code = '2120.2';

// --- STUDENTS ---
MERGE (s:Student {id: 'STU_RANI'}) SET s.name = 'Rani', s.semester = 3, s.max_credits = 24;
MERGE (s:Student {id: 'STU_BUDI'}) SET s.name = 'Budi', s.semester = 4, s.max_credits = 24;
MERGE (s:Student {id: 'STU_SARI'}) SET s.name = 'Sari', s.semester = 4, s.max_credits = 24;

// --- PREREQUISITES (PREREQUISITE_OF) WITH COURSE NAME COMMENTS ---
// Dasar Pemrograman -> Struktur Data
MATCH (a:Course {code: 'EF234101'}), (b:Course {code: 'EF234201'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Organisasi Komputer -> Sistem Operasi
MATCH (a:Course {code: 'EF234203'}), (b:Course {code: 'EF234202'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Sistem Digital -> Organisasi Komputer
MATCH (a:Course {code: 'EF234102'}), (b:Course {code: 'EF234203'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Sistem Digital -> Komputasi Numerik
MATCH (a:Course {code: 'EF234102'}), (b:Course {code: 'EF234204'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Kalkulus 1 -> Kalkulus 2
MATCH (a:Course {code: 'SM234101'}), (b:Course {code: 'SM234201'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Sistem Basis Data -> Pemrograman Web
MATCH (a:Course {code: 'EF234104'}), (b:Course {code: 'EF234301'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Struktur Data -> Pemrograman Berorientasi Objek
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EF234302'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Sistem Operasi -> Jaringan Komputer
MATCH (a:Course {code: 'EF234202'}), (b:Course {code: 'EF234303'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Kalkulus 2 -> Teori Graf
MATCH (a:Course {code: 'SM234201'}), (b:Course {code: 'EF234304'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Kalkulus 2 -> Matematika Diskrit
MATCH (a:Course {code: 'SM234201'}), (b:Course {code: 'EF234305'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Struktur Data -> Konsep Kecerdasan Artifisial
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EK234201'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Sistem Basis Data -> Manajemen Basis Data
MATCH (a:Course {code: 'EF234104'}), (b:Course {code: 'EF234404'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Struktur Data -> Perancangan dan Analisis Algoritma
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EF234405'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Matematika Diskrit -> Perancangan dan Analisis Algoritma
MATCH (a:Course {code: 'EF234305'}), (b:Course {code: 'EF234405'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Konsep Kecerdasan Artifisial -> Pembelajaran Mesin
MATCH (a:Course {code: 'EK234201'}), (b:Course {code: 'EF234406'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pemrograman Berorientasi Objek -> Perancangan Perangkat Lunak
MATCH (a:Course {code: 'EF234302'}), (b:Course {code: 'ER234301'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Kalkulus 2 -> Probabilitas dan Statistik
MATCH (a:Course {code: 'SM234201'}), (b:Course {code: 'EF234402'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pembelajaran Mesin -> Pengolahan Citra dan Visi Komputer
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234517'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pembelajaran Mesin -> Penambangan Data
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234518'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Teknologi Antar Jaringan
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234506'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Jaringan Nirkabel
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234507'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan Perangkat Lunak -> Interaksi Manusia dan Komputer
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'EF234602'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Komputasi Bergerak
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234604'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Keamanan Jaringan
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234606'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Organisasi Komputer -> Keamanan Aplikasi
MATCH (a:Course {code: 'EF234203'}), (b:Course {code: 'EF234607'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Sistem Operasi -> Keamanan Aplikasi
MATCH (a:Course {code: 'EF234202'}), (b:Course {code: 'EF234607'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pemrograman Web -> Pemrograman Berbasis Antarmuka
MATCH (a:Course {code: 'EF234301'}), (b:Course {code: 'EF234608'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pemodelan dan Simulasi -> Simulasi Sistem Dinamis
MATCH (a:Course {code: 'EF234503'}), (b:Course {code: 'EF234609'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pemodelan dan Simulasi -> Simulasi Berbasis Agen
MATCH (a:Course {code: 'EF234503'}), (b:Course {code: 'EF234610'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Manajemen Basis Data -> Audit Sistem
MATCH (a:Course {code: 'EF234404'}), (b:Course {code: 'EF234615'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pembelajaran Mesin -> Pemelajaran Mendalam
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234619'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan Perangkat Lunak -> Konstruksi Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'ER234402'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan Perangkat Lunak -> Kualitas Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'ER234503'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pemrograman Jaringan -> Forensik Digital
MATCH (a:Course {code: 'EF234401'}), (b:Course {code: 'EF234705'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan dan Analisis Algoritma -> Pemrograman Pengolahan Sinyal
MATCH (a:Course {code: 'EF234405'}), (b:Course {code: 'EF234706'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Probabilitas dan Statistik -> Analisis Data Multivariat
MATCH (a:Course {code: 'EF234402'}), (b:Course {code: 'EF234708'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pemodelan dan Simulasi -> Simulasi Berorientasi Objek
MATCH (a:Course {code: 'EF234503'}), (b:Course {code: 'EF234709'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Grafika Komputer -> Realitas X
MATCH (a:Course {code: 'EF234504'}), (b:Course {code: 'EF234711'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan Perangkat Lunak -> Arsitektur Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'ER234403'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan Perangkat Lunak -> Evolusi Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'ER234505'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Komputasi Pervasif dan Jaringan Sensor
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234625'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Keamanan Informasi
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234502'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Probabilitas dan Statistik -> Pemodelan dan Simulasi
MATCH (a:Course {code: 'EF234402'}), (b:Course {code: 'EF234503'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Manajemen Basis Data -> Rekayasa Sistem Berbasis Pengetahuan
MATCH (a:Course {code: 'EF234404'}), (b:Course {code: 'EF234505'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Konsep Kecerdasan Artifisial -> Rekayasa Sistem Berbasis Pengetahuan
MATCH (a:Course {code: 'EK234201'}), (b:Course {code: 'EF234505'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Sistem Operasi -> Sistem Terdistribusi
MATCH (a:Course {code: 'EF234202'}), (b:Course {code: 'EF234508'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Sistem Terdistribusi
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234508'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Struktur Data -> Pemrograman Kompetitif
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EF234509'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan dan Analisis Algoritma -> Pemrograman Kompetitif
MATCH (a:Course {code: 'EF234405'}), (b:Course {code: 'EF234509'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Konsep Pengembangan Perangkat Lunak -> Manajemen Proyek Perangkat Lunak
MATCH (a:Course {code: 'EF234307'}), (b:Course {code: 'EF234512'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan Perangkat Lunak -> Manajemen Proyek Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'EF234512'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Teknologi IoT
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234703'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Sistem Operasi -> Komputasi Awan
MATCH (a:Course {code: 'EF234202'}), (b:Course {code: 'EF234704'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> Komputasi Awan
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234704'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Struktur Data -> Pemrograman Data Sains Terapan
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EF234707'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pembelajaran Mesin -> Pemrograman Data Sains Terapan
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234707'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Manajemen Basis Data -> Data Besar
MATCH (a:Course {code: 'EF234404'}), (b:Course {code: 'EF234712'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Aljabar Linier -> Komputasi Kuantum
MATCH (a:Course {code: 'EF234103'}), (b:Course {code: 'EF234713'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pembelajaran Mesin -> Penambangan Teks
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EK234501'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Penambangan Data -> Penambangan Teks
MATCH (a:Course {code: 'EF234518'}), (b:Course {code: 'EK234501'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Konsep Kecerdasan Artifisial -> Robotika
MATCH (a:Course {code: 'EK234201'}), (b:Course {code: 'EF234726'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan dan Analisis Algoritma -> T.K. Algoritma dan Pemrograman
MATCH (a:Course {code: 'EF234405'}), (b:Course {code: 'EF234714'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> T.K. Teknologi Jaringan dan Keamanan Siber Cerdas
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234715'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Grafika Komputer -> T.K. Grafika, Interaksi, Gim, dan Analitik
MATCH (a:Course {code: 'EF234504'}), (b:Course {code: 'EF234716'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Jaringan Komputer -> T.K. Komputasi Berbasis Jaringan
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234717'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pembelajaran Mesin -> T.K. Komputasi Cerdas dan Visi
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234718'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Manajemen Basis Data -> T.K. Manajemen Cerdas Informasi
MATCH (a:Course {code: 'EF234404'}), (b:Course {code: 'EF234719'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Pemodelan dan Simulasi -> T.K. Pemodelan dan Komputasi Terapan
MATCH (a:Course {code: 'EF234503'}), (b:Course {code: 'EF234720'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';
// Perancangan Perangkat Lunak -> T.K. Rekayasa Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'EF234721'}) MERGE (a)-[rel:PREREQUISITE_OF]->(b) SET rel.min_grade = 'D', rel.logic_group = 'AND';

// --- COURSE TOPICS (COVERS) ---
// Dasar Pemrograman covers AP
MATCH (c:Course {code: 'EF234101'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Sistem Digital covers NETICS
MATCH (c:Course {code: 'EF234102'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// Aljabar Linier covers AMC
MATCH (c:Course {code: 'EF234103'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Sistem Basis Data covers IIM
MATCH (c:Course {code: 'EF234104'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Kalkulus 1 covers GENERAL
MATCH (c:Course {code: 'SM234101'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Pengantar Teknologi Elektro dan Informatika Cerdas covers GENERAL
MATCH (c:Course {code: 'EE234101'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Struktur Data covers AP
MATCH (c:Course {code: 'EF234201'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Sistem Operasi covers NETICS
MATCH (c:Course {code: 'EF234202'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// Organisasi Komputer covers NETICS
MATCH (c:Course {code: 'EF234203'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// Komputasi Numerik covers AMC
MATCH (c:Course {code: 'EF234204'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Kalkulus 2 covers GENERAL
MATCH (c:Course {code: 'SM234201'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Web covers AP
MATCH (c:Course {code: 'EF234301'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Berorientasi Objek covers AP
MATCH (c:Course {code: 'EF234302'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Jaringan Komputer covers NETICS
MATCH (c:Course {code: 'EF234303'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// Teori Graf covers AMC
MATCH (c:Course {code: 'EF234304'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Matematika Diskrit covers AMC
MATCH (c:Course {code: 'EF234305'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Konsep Pengembangan Perangkat Lunak covers SE
MATCH (c:Course {code: 'EF234307'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Konsep Kecerdasan Artifisial covers ICV
MATCH (c:Course {code: 'EK234201'}), (t:Topic {id: 'ICV'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Jaringan covers NCC
MATCH (c:Course {code: 'EF234401'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// Probabilitas dan Statistik covers AMC
MATCH (c:Course {code: 'EF234402'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Otomata covers AMC
MATCH (c:Course {code: 'EF234403'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Manajemen Basis Data covers IIM
MATCH (c:Course {code: 'EF234404'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Perancangan dan Analisis Algoritma covers AP
MATCH (c:Course {code: 'EF234405'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Pembelajaran Mesin covers ICV
MATCH (c:Course {code: 'EF234406'}), (t:Topic {id: 'ICV'}) MERGE (c)-[:COVERS]->(t);
// Perancangan Perangkat Lunak covers SE
MATCH (c:Course {code: 'ER234301'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Berbasis Kerangka Kerja covers AP
MATCH (c:Course {code: 'EF234501'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Keamanan Informasi covers NCC
MATCH (c:Course {code: 'EF234502'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// Pemodelan dan Simulasi covers AMC
MATCH (c:Course {code: 'EF234503'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Grafika Komputer covers GIGA
MATCH (c:Course {code: 'EF234504'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Rekayasa Sistem Berbasis Pengetahuan covers IIM
MATCH (c:Course {code: 'EF234505'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Teknologi Antar Jaringan covers NETICS
MATCH (c:Course {code: 'EF234506'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// Jaringan Nirkabel covers NETICS
MATCH (c:Course {code: 'EF234507'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// Sistem Terdistribusi covers NCC
MATCH (c:Course {code: 'EF234508'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Kompetitif covers AP
MATCH (c:Course {code: 'EF234509'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Riset Operasi covers AMC
MATCH (c:Course {code: 'EF234510'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Teknik Pengembangan Gim covers GIGA
MATCH (c:Course {code: 'EF234511'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Manajemen Proyek Perangkat Lunak covers SE
MATCH (c:Course {code: 'EF234512'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Sistem Perusahaan covers IIM
MATCH (c:Course {code: 'EF234513'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Tata Kelola Teknologi Informasi covers IIM
MATCH (c:Course {code: 'EF234514'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Rekayasa Kebutuhan covers SE
MATCH (c:Course {code: 'EF234515'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Pengolahan Citra dan Visi Komputer covers ICV
MATCH (c:Course {code: 'EF234517'}), (t:Topic {id: 'ICV'}) MERGE (c)-[:COVERS]->(t);
// Penambangan Data covers ICV
MATCH (c:Course {code: 'EF234518'}), (t:Topic {id: 'ICV'}) MERGE (c)-[:COVERS]->(t);
// Pengantar Sistem Cerdas (Pengayaan) covers GENERAL
MATCH (c:Course {code: 'EF234519'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Pengantar Pengembangan Gim (Pengayaan) covers GENERAL
MATCH (c:Course {code: 'EF234520'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Pengantar Teknologi Basis Data (Pengayaan) covers GENERAL
MATCH (c:Course {code: 'EF234521'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Perangkat Bergerak covers AP
MATCH (c:Course {code: 'EF234601'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Interaksi Manusia dan Komputer covers GIGA
MATCH (c:Course {code: 'EF234602'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Kerja Praktik covers GENERAL
MATCH (c:Course {code: 'EF234603'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Komputasi Bergerak covers NCC
MATCH (c:Course {code: 'EF234604'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// Proyek Puncak covers GENERAL
MATCH (c:Course {code: 'EF234605'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Keamanan Jaringan covers NCC
MATCH (c:Course {code: 'EF234606'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// Keamanan Aplikasi covers NETICS
MATCH (c:Course {code: 'EF234607'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Berbasis Antarmuka covers AP
MATCH (c:Course {code: 'EF234608'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Simulasi Sistem Dinamis covers AMC
MATCH (c:Course {code: 'EF234609'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Simulasi Berbasis Agen covers AMC
MATCH (c:Course {code: 'EF234610'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Teknik Peramalan covers AMC
MATCH (c:Course {code: 'EF234611'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Animasi Komputer dan Pemodelan 3D covers GIGA
MATCH (c:Course {code: 'EF234612'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Gim Edukasi dan Simulasi covers GIGA
MATCH (c:Course {code: 'EF234613'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Desain Pengalaman Pengguna covers GIGA
MATCH (c:Course {code: 'EF234614'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Audit Sistem covers IIM
MATCH (c:Course {code: 'EF234615'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Basis Data Terdistribusi covers IIM
MATCH (c:Course {code: 'EF234616'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Sistem Informasi Geografis covers IIM
MATCH (c:Course {code: 'EF234617'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Mesin Gim covers GIGA
MATCH (c:Course {code: 'EF234618'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Pemelajaran Mendalam covers ICV
MATCH (c:Course {code: 'EF234619'}), (t:Topic {id: 'ICV'}) MERGE (c)-[:COVERS]->(t);
// Pengantar Proses Penambangan (Pengayaan) covers GENERAL
MATCH (c:Course {code: 'EF234620'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Pengantar Logika dan Pemrograman (Pengayaan) covers GENERAL
MATCH (c:Course {code: 'EF234621'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Komputasi Pervasif dan Jaringan Sensor covers NCC
MATCH (c:Course {code: 'EF234625'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// Penambangan Teks covers ICV
MATCH (c:Course {code: 'EK234501'}), (t:Topic {id: 'ICV'}) MERGE (c)-[:COVERS]->(t);
// Konstruksi Perangkat Lunak covers SE
MATCH (c:Course {code: 'ER234402'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Kualitas Perangkat Lunak covers SE
MATCH (c:Course {code: 'ER234503'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Agama Islam covers GENERAL
MATCH (c:Course {code: 'UG234901'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Agama Kristen covers GENERAL
MATCH (c:Course {code: 'UG234902'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Agama Katolik covers GENERAL
MATCH (c:Course {code: 'UG234903'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Agama Hindu covers GENERAL
MATCH (c:Course {code: 'UG234904'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Agama Buddha covers GENERAL
MATCH (c:Course {code: 'UG234905'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Agama Khonghucu covers GENERAL
MATCH (c:Course {code: 'UG234906'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Kewarganegaraan covers GENERAL
MATCH (c:Course {code: 'UG234913'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Bahasa Inggris covers GENERAL
MATCH (c:Course {code: 'UG234914'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Kewirausahaan Berbasis Teknologi covers GENERAL
MATCH (c:Course {code: 'UG234915'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Kuliah Kerja Nyata Tematik (Pengayaan) covers GENERAL
MATCH (c:Course {code: 'UG234917'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Etika Profesi covers GENERAL
MATCH (c:Course {code: 'EF234701'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Proposal Tugas Akhir covers GENERAL
MATCH (c:Course {code: 'EF234702'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Teknologi IoT covers NETICS
MATCH (c:Course {code: 'EF234703'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// Komputasi Awan covers NCC
MATCH (c:Course {code: 'EF234704'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// Forensik Digital covers NCC
MATCH (c:Course {code: 'EF234705'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Pengolahan Sinyal covers AP
MATCH (c:Course {code: 'EF234706'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Pemrograman Data Sains Terapan covers AP
MATCH (c:Course {code: 'EF234707'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// Analisis Data Multivariat covers AMC
MATCH (c:Course {code: 'EF234708'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Simulasi Berorientasi Objek covers AMC
MATCH (c:Course {code: 'EF234709'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// Gim Cerdas covers GIGA
MATCH (c:Course {code: 'EF234710'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Realitas X covers GIGA
MATCH (c:Course {code: 'EF234711'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// Data Besar covers IIM
MATCH (c:Course {code: 'EF234712'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// Komputasi Kuantum covers IIM
MATCH (c:Course {code: 'EF234713'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// T.K. Algoritma dan Pemrograman covers AP
MATCH (c:Course {code: 'EF234714'}), (t:Topic {id: 'AP'}) MERGE (c)-[:COVERS]->(t);
// T.K. Teknologi Jaringan dan Keamanan Siber Cerdas covers NETICS
MATCH (c:Course {code: 'EF234715'}), (t:Topic {id: 'NETICS'}) MERGE (c)-[:COVERS]->(t);
// T.K. Grafika, Interaksi, Gim, dan Analitik covers GIGA
MATCH (c:Course {code: 'EF234716'}), (t:Topic {id: 'GIGA'}) MERGE (c)-[:COVERS]->(t);
// T.K. Komputasi Berbasis Jaringan covers NCC
MATCH (c:Course {code: 'EF234717'}), (t:Topic {id: 'NCC'}) MERGE (c)-[:COVERS]->(t);
// T.K. Komputasi Cerdas dan Visi covers ICV
MATCH (c:Course {code: 'EF234718'}), (t:Topic {id: 'ICV'}) MERGE (c)-[:COVERS]->(t);
// T.K. Manajemen Cerdas Informasi covers IIM
MATCH (c:Course {code: 'EF234719'}), (t:Topic {id: 'IIM'}) MERGE (c)-[:COVERS]->(t);
// T.K. Pemodelan dan Komputasi Terapan covers AMC
MATCH (c:Course {code: 'EF234720'}), (t:Topic {id: 'AMC'}) MERGE (c)-[:COVERS]->(t);
// T.K. Rekayasa Perangkat Lunak covers SE
MATCH (c:Course {code: 'EF234721'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Magang covers GENERAL
MATCH (c:Course {code: 'EF234722'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Robotika covers ICV
MATCH (c:Course {code: 'EF234726'}), (t:Topic {id: 'ICV'}) MERGE (c)-[:COVERS]->(t);
// Arsitektur Perangkat Lunak covers SE
MATCH (c:Course {code: 'ER234403'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Evolusi Perangkat Lunak covers SE
MATCH (c:Course {code: 'ER234505'}), (t:Topic {id: 'SE'}) MERGE (c)-[:COVERS]->(t);
// Pancasila covers GENERAL
MATCH (c:Course {code: 'UG234911'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Bahasa Indonesia covers GENERAL
MATCH (c:Course {code: 'UG234912'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Aplikasi Teknologi & Transformasi Digital covers GENERAL
MATCH (c:Course {code: 'UG234916'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);
// Tugas Akhir covers GENERAL
MATCH (c:Course {code: 'EF234801'}), (t:Topic {id: 'GENERAL'}) MERGE (c)-[:COVERS]->(t);

// --- COURSE SKILLS (TEACHES_SKILL) ---
// Dasar Pemrograman teaches SK01
MATCH (c:Course {code: 'EF234101'}), (k:Skill {id: 'SK01'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Dasar Pemrograman teaches SK22
MATCH (c:Course {code: 'EF234101'}), (k:Skill {id: 'SK22'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Sistem Digital teaches SK12
MATCH (c:Course {code: 'EF234102'}), (k:Skill {id: 'SK12'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Aljabar Linier teaches SK03
MATCH (c:Course {code: 'EF234103'}), (k:Skill {id: 'SK03'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Sistem Basis Data teaches SK05
MATCH (c:Course {code: 'EF234104'}), (k:Skill {id: 'SK05'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Kalkulus 1 teaches SK03
MATCH (c:Course {code: 'SM234101'}), (k:Skill {id: 'SK03'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pengantar Teknologi Elektro dan Informatika Cerdas teaches SK36
MATCH (c:Course {code: 'EE234101'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Struktur Data teaches SK02
MATCH (c:Course {code: 'EF234201'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Struktur Data teaches SK22
MATCH (c:Course {code: 'EF234201'}), (k:Skill {id: 'SK22'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Sistem Operasi teaches SK12
MATCH (c:Course {code: 'EF234202'}), (k:Skill {id: 'SK12'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Organisasi Komputer teaches SK12
MATCH (c:Course {code: 'EF234203'}), (k:Skill {id: 'SK12'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Komputasi Numerik teaches SK03
MATCH (c:Course {code: 'EF234204'}), (k:Skill {id: 'SK03'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Kalkulus 2 teaches SK03
MATCH (c:Course {code: 'SM234201'}), (k:Skill {id: 'SK03'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Web teaches SK17
MATCH (c:Course {code: 'EF234301'}), (k:Skill {id: 'SK17'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Web teaches SK18
MATCH (c:Course {code: 'EF234301'}), (k:Skill {id: 'SK18'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Berorientasi Objek teaches SK19
MATCH (c:Course {code: 'EF234302'}), (k:Skill {id: 'SK19'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Jaringan Komputer teaches SK11
MATCH (c:Course {code: 'EF234303'}), (k:Skill {id: 'SK11'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Teori Graf teaches SK02
MATCH (c:Course {code: 'EF234304'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Matematika Diskrit teaches SK02
MATCH (c:Course {code: 'EF234305'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Konsep Pengembangan Perangkat Lunak teaches SK20
MATCH (c:Course {code: 'EF234307'}), (k:Skill {id: 'SK20'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Konsep Kecerdasan Artifisial teaches SK10
MATCH (c:Course {code: 'EK234201'}), (k:Skill {id: 'SK10'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Jaringan teaches SK11
MATCH (c:Course {code: 'EF234401'}), (k:Skill {id: 'SK11'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Probabilitas dan Statistik teaches SK04
MATCH (c:Course {code: 'EF234402'}), (k:Skill {id: 'SK04'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Otomata teaches SK02
MATCH (c:Course {code: 'EF234403'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Manajemen Basis Data teaches SK05
MATCH (c:Course {code: 'EF234404'}), (k:Skill {id: 'SK05'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Perancangan dan Analisis Algoritma teaches SK02
MATCH (c:Course {code: 'EF234405'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pembelajaran Mesin teaches SK06
MATCH (c:Course {code: 'EF234406'}), (k:Skill {id: 'SK06'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Perancangan Perangkat Lunak teaches SK20
MATCH (c:Course {code: 'ER234301'}), (k:Skill {id: 'SK20'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Perancangan Perangkat Lunak teaches SK19
MATCH (c:Course {code: 'ER234301'}), (k:Skill {id: 'SK19'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Berbasis Kerangka Kerja teaches SK18
MATCH (c:Course {code: 'EF234501'}), (k:Skill {id: 'SK18'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Keamanan Informasi teaches SK13
MATCH (c:Course {code: 'EF234502'}), (k:Skill {id: 'SK13'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemodelan dan Simulasi teaches SK32
MATCH (c:Course {code: 'EF234503'}), (k:Skill {id: 'SK32'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Grafika Komputer teaches SK27
MATCH (c:Course {code: 'EF234504'}), (k:Skill {id: 'SK27'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Rekayasa Sistem Berbasis Pengetahuan teaches SK10
MATCH (c:Course {code: 'EF234505'}), (k:Skill {id: 'SK10'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Teknologi Antar Jaringan teaches SK11
MATCH (c:Course {code: 'EF234506'}), (k:Skill {id: 'SK11'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Jaringan Nirkabel teaches SK11
MATCH (c:Course {code: 'EF234507'}), (k:Skill {id: 'SK11'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Sistem Terdistribusi teaches SK33
MATCH (c:Course {code: 'EF234508'}), (k:Skill {id: 'SK33'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Kompetitif teaches SK02
MATCH (c:Course {code: 'EF234509'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Riset Operasi teaches SK32
MATCH (c:Course {code: 'EF234510'}), (k:Skill {id: 'SK32'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Teknik Pengembangan Gim teaches SK28
MATCH (c:Course {code: 'EF234511'}), (k:Skill {id: 'SK28'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Manajemen Proyek Perangkat Lunak teaches SK38
MATCH (c:Course {code: 'EF234512'}), (k:Skill {id: 'SK38'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Sistem Perusahaan teaches SK31
MATCH (c:Course {code: 'EF234513'}), (k:Skill {id: 'SK31'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Tata Kelola Teknologi Informasi teaches SK34
MATCH (c:Course {code: 'EF234514'}), (k:Skill {id: 'SK34'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Rekayasa Kebutuhan teaches SK31
MATCH (c:Course {code: 'EF234515'}), (k:Skill {id: 'SK31'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pengolahan Citra dan Visi Komputer teaches SK25
MATCH (c:Course {code: 'EF234517'}), (k:Skill {id: 'SK25'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Penambangan Data teaches SK08
MATCH (c:Course {code: 'EF234518'}), (k:Skill {id: 'SK08'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pengantar Sistem Cerdas (Pengayaan) teaches SK06
MATCH (c:Course {code: 'EF234519'}), (k:Skill {id: 'SK06'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pengantar Pengembangan Gim (Pengayaan) teaches SK28
MATCH (c:Course {code: 'EF234520'}), (k:Skill {id: 'SK28'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pengantar Teknologi Basis Data (Pengayaan) teaches SK05
MATCH (c:Course {code: 'EF234521'}), (k:Skill {id: 'SK05'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Agama Islam teaches SK37
MATCH (c:Course {code: 'UG234901'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Agama Kristen teaches SK37
MATCH (c:Course {code: 'UG234902'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Agama Katolik teaches SK37
MATCH (c:Course {code: 'UG234903'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Agama Hindu teaches SK37
MATCH (c:Course {code: 'UG234904'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Agama Buddha teaches SK37
MATCH (c:Course {code: 'UG234905'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Agama Khonghucu teaches SK37
MATCH (c:Course {code: 'UG234906'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Kewarganegaraan teaches SK37
MATCH (c:Course {code: 'UG234913'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Bahasa Inggris teaches SK36
MATCH (c:Course {code: 'UG234914'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Kewirausahaan Berbasis Teknologi teaches SK38
MATCH (c:Course {code: 'UG234915'}), (k:Skill {id: 'SK38'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Kuliah Kerja Nyata Tematik (Pengayaan) teaches SK36
MATCH (c:Course {code: 'UG234917'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Perangkat Bergerak teaches SK24
MATCH (c:Course {code: 'EF234601'}), (k:Skill {id: 'SK24'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Interaksi Manusia dan Komputer teaches SK21
MATCH (c:Course {code: 'EF234602'}), (k:Skill {id: 'SK21'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Kerja Praktik teaches SK36
MATCH (c:Course {code: 'EF234603'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Kerja Praktik teaches SK38
MATCH (c:Course {code: 'EF234603'}), (k:Skill {id: 'SK38'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Komputasi Bergerak teaches SK11
MATCH (c:Course {code: 'EF234604'}), (k:Skill {id: 'SK11'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Proyek Puncak teaches SK20
MATCH (c:Course {code: 'EF234605'}), (k:Skill {id: 'SK20'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Proyek Puncak teaches SK38
MATCH (c:Course {code: 'EF234605'}), (k:Skill {id: 'SK38'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Keamanan Jaringan teaches SK14
MATCH (c:Course {code: 'EF234606'}), (k:Skill {id: 'SK14'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Keamanan Aplikasi teaches SK15
MATCH (c:Course {code: 'EF234607'}), (k:Skill {id: 'SK15'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Berbasis Antarmuka teaches SK17
MATCH (c:Course {code: 'EF234608'}), (k:Skill {id: 'SK17'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Berbasis Antarmuka teaches SK18
MATCH (c:Course {code: 'EF234608'}), (k:Skill {id: 'SK18'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Simulasi Sistem Dinamis teaches SK32
MATCH (c:Course {code: 'EF234609'}), (k:Skill {id: 'SK32'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Simulasi Berbasis Agen teaches SK32
MATCH (c:Course {code: 'EF234610'}), (k:Skill {id: 'SK32'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Teknik Peramalan teaches SK04
MATCH (c:Course {code: 'EF234611'}), (k:Skill {id: 'SK04'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Animasi Komputer dan Pemodelan 3D teaches SK27
MATCH (c:Course {code: 'EF234612'}), (k:Skill {id: 'SK27'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Gim Edukasi dan Simulasi teaches SK28
MATCH (c:Course {code: 'EF234613'}), (k:Skill {id: 'SK28'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Desain Pengalaman Pengguna teaches SK21
MATCH (c:Course {code: 'EF234614'}), (k:Skill {id: 'SK21'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Audit Sistem teaches SK34
MATCH (c:Course {code: 'EF234615'}), (k:Skill {id: 'SK34'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Basis Data Terdistribusi teaches SK33
MATCH (c:Course {code: 'EF234616'}), (k:Skill {id: 'SK33'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Sistem Informasi Geografis teaches SK08
MATCH (c:Course {code: 'EF234617'}), (k:Skill {id: 'SK08'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Mesin Gim teaches SK28
MATCH (c:Course {code: 'EF234618'}), (k:Skill {id: 'SK28'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemelajaran Mendalam teaches SK07
MATCH (c:Course {code: 'EF234619'}), (k:Skill {id: 'SK07'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pengantar Proses Penambangan (Pengayaan) teaches SK08
MATCH (c:Course {code: 'EF234620'}), (k:Skill {id: 'SK08'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pengantar Logika dan Pemrograman (Pengayaan) teaches SK02
MATCH (c:Course {code: 'EF234621'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Komputasi Pervasif dan Jaringan Sensor teaches SK29
MATCH (c:Course {code: 'EF234625'}), (k:Skill {id: 'SK29'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Penambangan Teks teaches SK26
MATCH (c:Course {code: 'EK234501'}), (k:Skill {id: 'SK26'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Konstruksi Perangkat Lunak teaches SK20
MATCH (c:Course {code: 'ER234402'}), (k:Skill {id: 'SK20'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Konstruksi Perangkat Lunak teaches SK35
MATCH (c:Course {code: 'ER234402'}), (k:Skill {id: 'SK35'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Kualitas Perangkat Lunak teaches SK30
MATCH (c:Course {code: 'ER234503'}), (k:Skill {id: 'SK30'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pancasila teaches SK37
MATCH (c:Course {code: 'UG234911'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Bahasa Indonesia teaches SK36
MATCH (c:Course {code: 'UG234912'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Aplikasi Teknologi & Transformasi Digital teaches SK36
MATCH (c:Course {code: 'UG234916'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Etika Profesi teaches SK37
MATCH (c:Course {code: 'EF234701'}), (k:Skill {id: 'SK37'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Proposal Tugas Akhir teaches SK36
MATCH (c:Course {code: 'EF234702'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Teknologi IoT teaches SK29
MATCH (c:Course {code: 'EF234703'}), (k:Skill {id: 'SK29'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Komputasi Awan teaches SK23
MATCH (c:Course {code: 'EF234704'}), (k:Skill {id: 'SK23'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Forensik Digital teaches SK16
MATCH (c:Course {code: 'EF234705'}), (k:Skill {id: 'SK16'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Pengolahan Sinyal teaches SK01
MATCH (c:Course {code: 'EF234706'}), (k:Skill {id: 'SK01'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Data Sains Terapan teaches SK01
MATCH (c:Course {code: 'EF234707'}), (k:Skill {id: 'SK01'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Pemrograman Data Sains Terapan teaches SK08
MATCH (c:Course {code: 'EF234707'}), (k:Skill {id: 'SK08'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Analisis Data Multivariat teaches SK04
MATCH (c:Course {code: 'EF234708'}), (k:Skill {id: 'SK04'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Simulasi Berorientasi Objek teaches SK32
MATCH (c:Course {code: 'EF234709'}), (k:Skill {id: 'SK32'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Gim Cerdas teaches SK28
MATCH (c:Course {code: 'EF234710'}), (k:Skill {id: 'SK28'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Gim Cerdas teaches SK06
MATCH (c:Course {code: 'EF234710'}), (k:Skill {id: 'SK06'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Realitas X teaches SK27
MATCH (c:Course {code: 'EF234711'}), (k:Skill {id: 'SK27'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Data Besar teaches SK09
MATCH (c:Course {code: 'EF234712'}), (k:Skill {id: 'SK09'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Komputasi Kuantum teaches SK02
MATCH (c:Course {code: 'EF234713'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// T.K. Algoritma dan Pemrograman teaches SK02
MATCH (c:Course {code: 'EF234714'}), (k:Skill {id: 'SK02'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// T.K. Teknologi Jaringan dan Keamanan Siber Cerdas teaches SK11
MATCH (c:Course {code: 'EF234715'}), (k:Skill {id: 'SK11'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// T.K. Grafika, Interaksi, Gim, dan Analitik teaches SK27
MATCH (c:Course {code: 'EF234716'}), (k:Skill {id: 'SK27'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// T.K. Komputasi Berbasis Jaringan teaches SK33
MATCH (c:Course {code: 'EF234717'}), (k:Skill {id: 'SK33'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// T.K. Komputasi Cerdas dan Visi teaches SK25
MATCH (c:Course {code: 'EF234718'}), (k:Skill {id: 'SK25'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// T.K. Manajemen Cerdas Informasi teaches SK08
MATCH (c:Course {code: 'EF234719'}), (k:Skill {id: 'SK08'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// T.K. Pemodelan dan Komputasi Terapan teaches SK32
MATCH (c:Course {code: 'EF234720'}), (k:Skill {id: 'SK32'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// T.K. Rekayasa Perangkat Lunak teaches SK20
MATCH (c:Course {code: 'EF234721'}), (k:Skill {id: 'SK20'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Magang teaches SK36
MATCH (c:Course {code: 'EF234722'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Magang teaches SK38
MATCH (c:Course {code: 'EF234722'}), (k:Skill {id: 'SK38'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Robotika teaches SK06
MATCH (c:Course {code: 'EF234726'}), (k:Skill {id: 'SK06'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Arsitektur Perangkat Lunak teaches SK20
MATCH (c:Course {code: 'ER234403'}), (k:Skill {id: 'SK20'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Evolusi Perangkat Lunak teaches SK30
MATCH (c:Course {code: 'ER234505'}), (k:Skill {id: 'SK30'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Tugas Akhir teaches SK36
MATCH (c:Course {code: 'EF234801'}), (k:Skill {id: 'SK36'}) MERGE (c)-[:TEACHES_SKILL]->(k);
// Tugas Akhir teaches SK38
MATCH (c:Course {code: 'EF234801'}), (k:Skill {id: 'SK38'}) MERGE (c)-[:TEACHES_SKILL]->(k);

// --- PROFESSION SKILLS (REQUIRED_FOR) ---
MATCH (k:Skill {id: 'SK01'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK02'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK03'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK04'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK05'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK06'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK07'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK08'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK09'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK23'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.7;
MATCH (k:Skill {id: 'SK25'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.7;
MATCH (k:Skill {id: 'SK26'}), (j:Profession {id: 'PROF_DS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK11'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK12'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK13'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK14'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK15'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK16'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK01'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK23'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.7;
MATCH (k:Skill {id: 'SK34'}), (j:Profession {id: 'PROF_CS'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK01'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.7;
MATCH (k:Skill {id: 'SK02'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK05'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK17'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK18'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK19'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK20'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK21'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK23'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK30'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK35'}), (j:Profession {id: 'PROF_WD'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK01'}), (j:Profession {id: 'PROF_AI'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK03'}), (j:Profession {id: 'PROF_AI'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK06'}), (j:Profession {id: 'PROF_AI'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK10'}), (j:Profession {id: 'PROF_AI'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK25'}), (j:Profession {id: 'PROF_AI'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK07'}), (j:Profession {id: 'PROF_AI'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK22'}), (j:Profession {id: 'PROF_AI'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK26'}), (j:Profession {id: 'PROF_AI'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK01'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK11'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK12'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK13'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK14'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK15'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK16'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK23'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK29'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK33'}), (j:Profession {id: 'PROF_NC'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK01'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK02'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK19'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK21'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK24'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK17'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK18'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK20'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK33'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK36'}), (j:Profession {id: 'PROF_ME'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.7;
MATCH (k:Skill {id: 'SK05'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK13'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK34'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK31'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK30'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK35'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK38'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK36'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK37'}), (j:Profession {id: 'PROF_IT'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK01'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.9;
MATCH (k:Skill {id: 'SK03'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK04'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.95;
MATCH (k:Skill {id: 'SK32'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 1.0;
MATCH (k:Skill {id: 'SK02'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.85;
MATCH (k:Skill {id: 'SK09'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.7;
MATCH (k:Skill {id: 'SK33'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.75;
MATCH (k:Skill {id: 'SK36'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'essential', rel.weight = 0.8;
MATCH (k:Skill {id: 'SK37'}), (j:Profession {id: 'PROF_SM'}) MERGE (k)-[rel:REQUIRED_FOR]->(j) SET rel.importance = 'optional', rel.weight = 0.7;

// --- STUDENT TRANSCRIPTS (PASSED / FAILED) ---
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'EF234101'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'SM234101'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'AB';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'SM234201'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'B';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'EF234201'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'EF234104'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'EF234305'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'AB';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'EF234402'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'EF234404'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'AB';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'EK234201'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'B';
MATCH (s:Student {id: 'STU_RANI'}), (c:Course {code: 'EF234103'}) MERGE (s)-[rel:FAILED]->(c) SET rel.grade = 'E';
MATCH (s:Student {id: 'STU_BUDI'}), (c:Course {code: 'EF234101'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'AB';
MATCH (s:Student {id: 'STU_BUDI'}), (c:Course {code: 'EF234203'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'B';
MATCH (s:Student {id: 'STU_BUDI'}), (c:Course {code: 'EF234102'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'B';
MATCH (s:Student {id: 'STU_BUDI'}), (c:Course {code: 'EF234201'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'B';
MATCH (s:Student {id: 'STU_BUDI'}), (c:Course {code: 'EF234202'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_BUDI'}), (c:Course {code: 'EF234303'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_SARI'}), (c:Course {code: 'EF234104'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'AB';
MATCH (s:Student {id: 'STU_SARI'}), (c:Course {code: 'EF234101'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_SARI'}), (c:Course {code: 'EF234201'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'AB';
MATCH (s:Student {id: 'STU_SARI'}), (c:Course {code: 'EF234301'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_SARI'}), (c:Course {code: 'EF234302'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'A';
MATCH (s:Student {id: 'STU_SARI'}), (c:Course {code: 'EF234404'}) MERGE (s)-[rel:PASSED]->(c) SET rel.grade = 'B';
