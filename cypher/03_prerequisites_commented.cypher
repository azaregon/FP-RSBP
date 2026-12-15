// Standalone PREREQUISITE_OF relationships with course name comments

// Dasar Pemrograman -> Struktur Data
MATCH (a:Course {code: 'EF234101'}), (b:Course {code: 'EF234201'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Organisasi Komputer -> Sistem Operasi
MATCH (a:Course {code: 'EF234203'}), (b:Course {code: 'EF234202'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Sistem Digital -> Organisasi Komputer
MATCH (a:Course {code: 'EF234102'}), (b:Course {code: 'EF234203'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Sistem Digital -> Komputasi Numerik
MATCH (a:Course {code: 'EF234102'}), (b:Course {code: 'EF234204'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Kalkulus 1 -> Kalkulus 2
MATCH (a:Course {code: 'SM234101'}), (b:Course {code: 'SM234201'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Sistem Basis Data -> Pemrograman Web
MATCH (a:Course {code: 'EF234104'}), (b:Course {code: 'EF234301'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Struktur Data -> Pemrograman Berorientasi Objek
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EF234302'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Sistem Operasi -> Jaringan Komputer
MATCH (a:Course {code: 'EF234202'}), (b:Course {code: 'EF234303'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Kalkulus 2 -> Teori Graf
MATCH (a:Course {code: 'SM234201'}), (b:Course {code: 'EF234304'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Kalkulus 2 -> Matematika Diskrit
MATCH (a:Course {code: 'SM234201'}), (b:Course {code: 'EF234305'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Struktur Data -> Konsep Kecerdasan Artifisial
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EK234201'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Sistem Basis Data -> Manajemen Basis Data
MATCH (a:Course {code: 'EF234104'}), (b:Course {code: 'EF234404'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Struktur Data -> Perancangan dan Analisis Algoritma
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EF234405'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Matematika Diskrit -> Perancangan dan Analisis Algoritma
MATCH (a:Course {code: 'EF234305'}), (b:Course {code: 'EF234405'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Konsep Kecerdasan Artifisial -> Pembelajaran Mesin
MATCH (a:Course {code: 'EK234201'}), (b:Course {code: 'EF234406'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pemrograman Berorientasi Objek -> Perancangan Perangkat Lunak
MATCH (a:Course {code: 'EF234302'}), (b:Course {code: 'ER234301'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Kalkulus 2 -> Probabilitas dan Statistik
MATCH (a:Course {code: 'SM234201'}), (b:Course {code: 'EF234402'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pembelajaran Mesin -> Pengolahan Citra dan Visi Komputer
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234517'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pembelajaran Mesin -> Penambangan Data
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234518'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Teknologi Antar Jaringan
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234506'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Jaringan Nirkabel
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234507'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan Perangkat Lunak -> Interaksi Manusia dan Komputer
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'EF234602'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Komputasi Bergerak
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234604'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Keamanan Jaringan
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234606'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Organisasi Komputer -> Keamanan Aplikasi
MATCH (a:Course {code: 'EF234203'}), (b:Course {code: 'EF234607'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Sistem Operasi -> Keamanan Aplikasi
MATCH (a:Course {code: 'EF234202'}), (b:Course {code: 'EF234607'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pemrograman Web -> Pemrograman Berbasis Antarmuka
MATCH (a:Course {code: 'EF234301'}), (b:Course {code: 'EF234608'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pemodelan dan Simulasi -> Simulasi Sistem Dinamis
MATCH (a:Course {code: 'EF234503'}), (b:Course {code: 'EF234609'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pemodelan dan Simulasi -> Simulasi Berbasis Agen
MATCH (a:Course {code: 'EF234503'}), (b:Course {code: 'EF234610'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Manajemen Basis Data -> Audit Sistem
MATCH (a:Course {code: 'EF234404'}), (b:Course {code: 'EF234615'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pembelajaran Mesin -> Pemelajaran Mendalam
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234619'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan Perangkat Lunak -> Konstruksi Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'ER234402'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan Perangkat Lunak -> Kualitas Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'ER234503'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pemrograman Jaringan -> Forensik Digital
MATCH (a:Course {code: 'EF234401'}), (b:Course {code: 'EF234705'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan dan Analisis Algoritma -> Pemrograman Pengolahan Sinyal
MATCH (a:Course {code: 'EF234405'}), (b:Course {code: 'EF234706'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Probabilitas dan Statistik -> Analisis Data Multivariat
MATCH (a:Course {code: 'EF234402'}), (b:Course {code: 'EF234708'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pemodelan dan Simulasi -> Simulasi Berorientasi Objek
MATCH (a:Course {code: 'EF234503'}), (b:Course {code: 'EF234709'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Grafika Komputer -> Realitas X
MATCH (a:Course {code: 'EF234504'}), (b:Course {code: 'EF234711'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan Perangkat Lunak -> Arsitektur Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'ER234403'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan Perangkat Lunak -> Evolusi Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'ER234505'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Komputasi Pervasif dan Jaringan Sensor
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234625'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Keamanan Informasi
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234502'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Probabilitas dan Statistik -> Pemodelan dan Simulasi
MATCH (a:Course {code: 'EF234402'}), (b:Course {code: 'EF234503'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Manajemen Basis Data -> Rekayasa Sistem Berbasis Pengetahuan
MATCH (a:Course {code: 'EF234404'}), (b:Course {code: 'EF234505'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Konsep Kecerdasan Artifisial -> Rekayasa Sistem Berbasis Pengetahuan
MATCH (a:Course {code: 'EK234201'}), (b:Course {code: 'EF234505'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Sistem Operasi -> Sistem Terdistribusi
MATCH (a:Course {code: 'EF234202'}), (b:Course {code: 'EF234508'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Sistem Terdistribusi
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234508'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Struktur Data -> Pemrograman Kompetitif
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EF234509'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan dan Analisis Algoritma -> Pemrograman Kompetitif
MATCH (a:Course {code: 'EF234405'}), (b:Course {code: 'EF234509'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Konsep Pengembangan Perangkat Lunak -> Manajemen Proyek Perangkat Lunak
MATCH (a:Course {code: 'EF234307'}), (b:Course {code: 'EF234512'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan Perangkat Lunak -> Manajemen Proyek Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'EF234512'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Teknologi IoT
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234703'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Sistem Operasi -> Komputasi Awan
MATCH (a:Course {code: 'EF234202'}), (b:Course {code: 'EF234704'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> Komputasi Awan
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234704'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Struktur Data -> Pemrograman Data Sains Terapan
MATCH (a:Course {code: 'EF234201'}), (b:Course {code: 'EF234707'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pembelajaran Mesin -> Pemrograman Data Sains Terapan
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234707'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Manajemen Basis Data -> Data Besar
MATCH (a:Course {code: 'EF234404'}), (b:Course {code: 'EF234712'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Aljabar Linier -> Komputasi Kuantum
MATCH (a:Course {code: 'EF234103'}), (b:Course {code: 'EF234713'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pembelajaran Mesin -> Penambangan Teks
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EK234501'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Penambangan Data -> Penambangan Teks
MATCH (a:Course {code: 'EF234518'}), (b:Course {code: 'EK234501'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Konsep Kecerdasan Artifisial -> Robotika
MATCH (a:Course {code: 'EK234201'}), (b:Course {code: 'EF234726'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan dan Analisis Algoritma -> T.K. Algoritma dan Pemrograman
MATCH (a:Course {code: 'EF234405'}), (b:Course {code: 'EF234714'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> T.K. Teknologi Jaringan dan Keamanan Siber Cerdas
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234715'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Grafika Komputer -> T.K. Grafika, Interaksi, Gim, dan Analitik
MATCH (a:Course {code: 'EF234504'}), (b:Course {code: 'EF234716'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Jaringan Komputer -> T.K. Komputasi Berbasis Jaringan
MATCH (a:Course {code: 'EF234303'}), (b:Course {code: 'EF234717'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pembelajaran Mesin -> T.K. Komputasi Cerdas dan Visi
MATCH (a:Course {code: 'EF234406'}), (b:Course {code: 'EF234718'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Manajemen Basis Data -> T.K. Manajemen Cerdas Informasi
MATCH (a:Course {code: 'EF234404'}), (b:Course {code: 'EF234719'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Pemodelan dan Simulasi -> T.K. Pemodelan dan Komputasi Terapan
MATCH (a:Course {code: 'EF234503'}), (b:Course {code: 'EF234720'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
// Perancangan Perangkat Lunak -> T.K. Rekayasa Perangkat Lunak
MATCH (a:Course {code: 'ER234301'}), (b:Course {code: 'EF234721'}) MERGE (a)-[:PREREQUISITE_OF {min_grade: 'D', logic_group: 'AND'}]->(b);
