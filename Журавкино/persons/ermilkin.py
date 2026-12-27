# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Филиппа Евдокимовича; вместе с ним записана в ревизии 1850 года (двор 24).
person("anastasija_merkurievna_ermilkina",
       mention("r1:Журавкино/57-6-118/1826/marriage/3/bride", "anastasija_merkurievna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f15/godmother", "anastasija_merkurievna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m10/mother", "anastasija_merkurievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member9", "anastasija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m31/mother", "anastasija_merkurievna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m18/mother", "anastasija_merkurievna_ermilkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f39/mother", "anastasija_merkurievna"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member17", "anastasija_merkurievna"))

# ai: Ермилкин; свидетель на свадьбе 1841 года (№ 4), где фамилия написана «Ермишкин». В ревизиях
# ai: 1834 и 1850 годов он без фамилии; в метрических книгах села фамилии становятся обычными к
# ai: концу 1830-х годов.
person("dmitrij_nikiforovich",
       mention("r1:Журавкино/57-6-68/1809/birth/m15/child", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m11/father", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f29/father", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m46/father", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m11/father", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member15", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m7/godfather", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m14/father", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m6/father", "dmitrij_nikiforovich_ermilkin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/4/witness3", "dmitrij_nikiforovich_ermishkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/4/witness2", "dmitrij_nikiforovich_ermilkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m15/father", "dmitrij_nikiforovich_ermilkin"),
       mention("r1:Журавкино/57-1-409/1842/death/m18/relative1", "dmitrij_nikiforovich_ermilkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member2", "dmitrij_nikiforovich"),
       name=Name(surname="Ермилкин", aliases=["Ермишкин"]))

person("fedor_daniilovich_ermilkin",
       mention("r1:Журавкино/57-6-63/1806/birth/m4/child", "fedor_daniilovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m13/godfather", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/5/groom", "fedor_daniilovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f6/father", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m35/father", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f10/father", "fedor_daniilovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/6/witness1", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/6/witness2", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f23/father", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f12/godfather", "fedor_daniilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member18", "fedor_daniilovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m8/father", "fedor_daniilovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m27/godfather", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/11/witness2", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m1/relative1", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/1/witness2", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/2/witness2", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/15/witness2", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f8/father", "fedor_daniilovich_ermilkin"),
       mention("r1:Журавкино/57-6-181/1838/marriage/6/witness2", "fedor_daniilovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/7/witness2", "fedor_daniilovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f5/godfather", "fedor_daniilovich_ermilkin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/15/relative2", "fedor_daniilovich_ermilkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/28/member1", "fedor_daniilovich"))

person("praskovja_fominichna_ermilkina",
       mention("r1:Журавкино/57-6-105/1822/marriage/5/bride", "praskovja_fominichna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f23/mother", "praskovja_fominichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member19", "praskovja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m8/mother", "praskovja_fominichna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/2/witness4", "praskovja_fominichna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f8/mother", "praskovja_fominichna_ermilkina"))

person("petr_filippovich_ermilkin",
       mention("r1:Журавкино/57-6-181/1838/birth/m18/child", "petr_filippovich_ermilkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member10", "petr_filippovich"))

person("vasilij_vasilevich",
       mention("r1:Журавкино/57-6-76/1811/marriage/4/groom", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m16/father", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m16/father", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m19/father", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f10/father", "vasilij_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member2", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/16/relative1", "vasilij_vasilevich_ermilkin"),
       mention("r1:Журавкино/57-1-409/1842/death/m24/deceased", "vasilij_vasilevich_ermilkin"),
       mention("r1:Журавкино/?-?-?/1848/marriage/11/relative2", "vasilij_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/27/member1", "vasilij_vasilevich"))

# ai: Ермилкина, жена Дмитрия Никифоровича. В ревизиях 1834 и 1850 годов она без фамилии; в
# ai: метрических книгах села фамилии становятся обычными к концу 1830-х годов.
person("evdokija_alekseevna_2",
       mention("r1:Журавкино/57-6-148/1832/birth/m11/mother", "evdokija_alekseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member16", "evdokija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m14/mother", "evdokija_alekseevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m6/mother", "evdokija_alekseevna_ermilkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m15/mother", "evdokija_alekseevna_ermilkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member3", "evdokija_alekseevna"))

person("daniil_vasilevich",
       mention("r1:Журавкино/12-1-229/1795/household/26/member14", "daniil_vasilevich"),
       mention("r1:Журавкино/57-6-45/1803/marriage/5/groom", "daniil_vasilevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m4/father", "daniil_vasilevich"),
       mention("r1:Журавкино/57-6-96/1818/death/f6/relative1", "daniil_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member24", "daniil_vasilevich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/7/relative2", "daniil_vasilevich_ermilkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m21/godfather", "daniil_vasilevich_ermilkin"))

person("erast_vasilevich_ermilkin",
       mention("r1:Журавкино/57-1-396/1819/birth/m19/child", "erast_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member6", "erast_vasilevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m13/godfather", "erast_vasilevich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/6/groom", "erast_vasilevich_ermilkin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m1/father", "erast_vasilevich_ermilkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m4/godfather", "erast_vasilevich_erminkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m32/father", "erast_vasilevich_ermilkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f8/godfather", "erast_vasilevich_ermilkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/27/member4", "erast_vasilevich"),
       name=Name(surname="Ермилкин", aliases=["Ерминкин"]))

person("akilina_ignatievna",
       mention("r1:Журавкино/57-6-148/1832/birth/f21/godmother", "akilina_ignatievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member4", "akilina_ignatievna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f3/godmother", "akilina_ignatievna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m11/godmother", "akilina_ignatievna"),
       mention("r1:Журавкино/57-6-181/1838/marriage/6/bride", "akilina_ignatievna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m1/mother", "akilina_ignatievna_ermilkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m32/mother", "akilina_ignatievna_ermilkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/27/member7", "akilina_ignatievna"))

# ai: Дочь Фёдора Даниловича Ермилкина, родилась 15.04.1823; 5.11.1841 (№ 15) вышла за Иосифа
# ai: Ивановича Данилина, в записи ей «19 лет».
person("irina_fedorovna_4",
       mention("r1:Журавкино/57-1-397/1823/birth/f6/child", "irina_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member21", "irina_fedorovna"),
       mention("r1:Журавкино/57-6-225/1841/marriage/15/bride", "irina_fedorovna_ermilkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m21/mother", "irina_fedorovna_danilina"))

person("vasilij_vasilevich_4",
       mention("r1:Журавкино/12-1-1385/1834/household/25/member7", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/16/groom", "vasilij_vasilevich_ermilkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/27/member6", "vasilij_vasilevich"))

person("irina_pavlovna_ermilkina",
       mention("r1:Журавкино/627-298-56/1880/marriage/20/bride", "irina_pavlovna_ermilkina"))

person("darja_kirillovna_ermilkina",
       mention("r1:Журавкино/57-6-148/1832/birth/m9/godmother", "darja_kirillovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m1/godmother", "darja_kirillovna_ermilkina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f2/godmother", "darja_kirillovna_ermilkina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m20/godmother", "darja_kirillovna"))

# ai: Сын Дмитрия Никифоровича Ермилкина: родился 8.04.1842 (мужская № 15), умер 24.09.1842 (мужская
# ai: № 18), «полгода». Василий, родившийся в том же году (мужская № 19), — сын Ивана Булдышева.
person("vasilij_dmitrievich_ermilkin",
       mention("r1:Журавкино/57-1-409/1842/birth/m15/child", "vasilij_dmitrievich_ermilkin"),
       mention("r1:Журавкино/57-1-409/1842/death/m18/deceased", "vasilij_dmitrievich_ermilkin"))

# ai: Имя писали по-разному: Трифилий (при крещении в 1822 году, в 1841, 1842, 1852 годах), «Трифил»
# ai: (ревизия 1834 года) и Трофим (ревизия 1850 года, двор 26). Человек один: жена Прасковья Антоновна и сын Сергей,
# ai: 1849 года рождения, у «Трофима» те же, что у Трифилия.
person("trifilij_zaharovich_ermilkin",
       mention("r1:Журавкино/57-6-105/1822/birth/m12/child", "trifilij_zaharovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member16", "trifilij_zaharovich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/5/groom", "trifilij_zaharovich_ermilkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m13/father", "trifilij_zaharovich_ermilkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/26/member3", "trofim_zaharovich"),
       mention("r1:Журавкино/57-1-425а/1852/birth/m8/father", "trifilij_zaharovich"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f8/father", "trifilij_zaharovich"),
       name=Name(aliases=["Трофим", "Трифон"]))

# ai: Из Каргашина, дочь Антона Лукьяновича; 26.01.1841 (№ 5), 19 лет, вышла за Трифилия Захаровича
# ai: Ермилкина. В ревизии 1850 года (двор 26) она жена «Трофима». Дети: Марк, 1842 года; Сергей,
# ai: 1849 года.
person("praskovja_antonovna_ermilkina",
       mention("r1:Журавкино/57-6-225/1841/marriage/5/bride", "praskovja_antonovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m13/mother", "praskovja_antonovna_ermilkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/26/member7", "praskovja_antonovna"),
       mention("r1:Журавкино/57-1-425а/1852/birth/m8/mother", "praskovja_antonovna"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f8/mother", "praskovja_antonovna"))

# ai: Ермилкин: с фамилией записан свидетелем в 1839 и 1840 годах и отцом жениха в 1841 году.
person("zahar_vasilevich",
       mention("r1:Журавкино/57-1-395/1817/marriage/8/groom", "zahar_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m12/father", "zahar_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m16/relative1", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f13/father", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/death/f18/relative1", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m12/father", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m36/father", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/3/witness2", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m9/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m46/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f19/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m11/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m16/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m22/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member14", "zahar_vasilevich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/witness4", "zahar_vasilevich_ermilkin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/10/witness3", "zahar_vasilevich_ermilkin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/5/relative1", "zahar_vasilevich_ermilkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/26/member2", "zahar_vasilevich"))
