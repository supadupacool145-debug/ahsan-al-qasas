// Every photo on the site. To swap one, change its line here.
// [image address, what it shows, photographer, licence, licence link, original page]
const T='https://thumb.wikimedia.org/wikipedia/commons/thumb/',U='https://upload.wikimedia.org/wikipedia/commons/',C='https://commons.wikimedia.org/wiki/File:';
const SA='https://creativecommons.org/licenses/by-sa/4.0',BY='https://creativecommons.org/licenses/by/4.0',GF='https://www.gnu.org/licenses/old-licenses/fdl-1.2.html';
const th=(d,n)=>T+d+'/'+n+'/960px-'+n;
const PHOTOS={
najaf:[th('6/69','Shrine_of_Imam_Ali_Najaf_August_2023.jpg'),'Shrine of Imam Ali, Najaf','Goudarz.memar','CC BY-SA 4.0',SA,C+'Shrine_of_Imam_Ali_Najaf_August_2023.jpg'],
karbala:[th('c/cb','Karbala.j.jpg'),'Shrine of Imam Husayn, Karbala','Alhakeem.ali','CC BY-SA 4.0',SA,C+'Karbala.j.jpg'],
abbas:[th('d/db','Al_Abbas_Mosque%2C_Shrine_Karbala.jpg'),'Shrine of Al-Abbas, Karbala','Muhammad Mahdi Karim','GFDL 1.2',GF,C+'Al_Abbas_Mosque,_Shrine_Karbala.jpg'],
kadhimiya:[th('f/f9','Al-Kadhimiya_Mosque%2C_Kadhmain_Shrine.jpg'),'Shrine of Imam al-Kazim and Imam al-Jawad, Kadhimiya','Muhammad Mahdi Karim','GFDL 1.2',GF,C+'Al-Kadhimiya_Mosque,_Kadhmain_Shrine.jpg'],
mashhad:[th('3/38','%D8%B5%D8%AD%D9%86_%D8%A7%DB%8C%D9%88%D8%A7%D9%86_%D8%B7%D9%84%D8%A7_%D9%88_%D8%B3%D9%82%D8%A7%D8%AE%D8%A7%D9%86%D9%87.jpg'),'Shrine of Imam al-Rida, Mashhad','AmirVarastehAhmadi','CC BY-SA 4.0',SA,'https://commons.wikimedia.org/wiki/Special:Redirect/page/110931749'],
samarra:[th('c/c4','%D8%A7%D8%AB%D9%86%D8%A7%D8%A1_%D8%A7%D8%AD%D9%8A%D8%A7%D8%A1_%D8%A7%D8%AD%D8%AF%D9%89_%D8%A7%D9%84%D8%B4%D8%B9%D8%A7%D8%A6%D8%B1_%D8%A7%D9%84%D8%AF%D9%8A%D9%86%D9%8A%D8%A9_%D9%81%D9%8A_%D8%A7%D9%84%D9%85%D8%AF%D9%8A%D9%86%D8%A9.jpg'),'Al-Askari Shrine, Samarra','Anas moheb','CC BY-SA 4.0',SA,'https://commons.wikimedia.org/wiki/Special:Redirect/page/107049913'],
baqi:[th('e/eb','Al-Baqi_Cemetery_2021.jpg'),'Al-Baqi cemetery, Medina','Saleh Al Hussain','CC BY 4.0',BY,C+'Al-Baqi_Cemetery_2021.jpg'],
medina:[th('0/0c','Masjid_Nabawi_The_Prophet%27s_Mosque%2C_Madina.jpg'),"The Prophet's Mosque, Medina",'Muhammad Mahdi Karim','GFDL 1.2',GF,C+"Masjid_Nabawi_The_Prophet%27s_Mosque,_Madina.jpg"],
kaaba:[th('8/89','The_Ka%27ba%2C_Great_Mosque_of_Mecca%2C_Saudi_Arabia_%284%29.jpg'),'The Kaaba, Mecca','Richard Mortel','CC BY 2.0','https://creativecommons.org/licenses/by/2.0',C+'The_Ka%27ba,_Great_Mosque_of_Mecca,_Saudi_Arabia_(4).jpg'],
kufa:[U+'b/b4/Kufa_Mosque.jpg','Great Mosque of Kufa','Ali Alturaihy','CC BY-SA 4.0',SA,C+'Kufa_Mosque.jpg'],
zaynab:[U+'3/34/Sayyidah_Zaynab_Mosque2021.jpg','Shrine of Sayyidah Zaynab, near Damascus','Amir Hesaminejad','CC BY 4.0',BY,C+'Sayyidah_Zaynab_Mosque2021.jpg'],
ruqayya:[th('f/fb','Sayyidah_Ruqayya_Mosque_01.jpg'),'Shrine of Sayyidah Ruqayya, Damascus','Bernard Gagnon','CC BY-SA 3.0','https://creativecommons.org/licenses/by-sa/3.0',C+'Sayyidah_Ruqayya_Mosque_01.jpg'],
qom:[U+'7/7c/Fatima_Masumeh_Shrine2021-06-11_13.jpg','Shrine of Fatima al-Masuma, Qom','Amir Hesaminejad','CC BY 4.0',BY,C+'Fatima_Masumeh_Shrine2021-06-11_13.jpg'],
hebron:[th('3/32','Hebron_Cave_of_the_Patriarchs.jpg'),'Ibrahimi Mosque, Hebron (al-Khalil)','Djampa','CC BY-SA 4.0',SA,C+'Hebron_Cave_of_the_Patriarchs.jpg'],
sinai:[th('3/36','Mount_Sinai_from_the_southwest.jpg'),'Mount Sinai, Egypt','Gerd Eichmann','CC BY-SA 4.0',SA,C+'Mount_Sinai_from_the_southwest.jpg'],
giza:[th('9/96','Pyramids_of_the_Giza_Necropolis.jpg'),'The pyramids of Giza, Egypt','KennyOMG','CC BY-SA 4.0',SA,C+'Pyramids_of_the_Giza_Necropolis.jpg'],
wheat:[th('a/a3','Vehn%C3%A4pelto_6.jpg'),'Wheat ready for harvest','kallerna','CC BY-SA 4.0',SA,C+'Vehn%C3%A4pelto_6.jpg'],
mualla:[th('0/05','Jannat_ul_Mualla_Cemetery.jpg'),'Al-Mualla (al-Hajun) cemetery, Mecca','Tubi719','CC BY-SA 4.0',SA,C+'Jannat_ul_Mualla_Cemetery.jpg'],
uhud:[th('e/e3','Jabal-e-Uhud.jpg'),'Mount Uhud, Medina','Bintladen','CC BY-SA 4.0',SA,C+'Jabal-e-Uhud.jpg'],
jamkaran:[th('8/8f','%D8%AC%D9%85%DA%A9%D8%B1%D8%A7%D9%86.jpg'),'Jamkaran Mosque, near Qom','AliAKHA','CC BY-SA 4.0',SA,'https://commons.wikimedia.org/wiki/Special:Redirect/page/63212090'],
aqsa:[th('d/dc','Jerusalem-A-Quds-2013%282%29-Aerial-Al-Aqsa_Mosque_Compound-%28south_exposure%29.jpg'),'Al-Aqsa compound, al-Quds','Godot13','CC BY-SA 4.0',SA,'https://commons.wikimedia.org/wiki/Special:Redirect/page/194292315']
};

// Photos used full width at the top of a page load a larger copy.
const BIG=['samarra','giza'];
// After running get-photos.py, this line is changed to true and the site uses the copies in /images.
const LOCAL=false;
if(LOCAL)for(const k in PHOTOS)PHOTOS[k][0]='images/'+k+'.jpg';

// A photo appears on a person's card only if the place belongs to them first. Everyone else gets their Arabic name.
const MAIN={najaf:'ali',karbala:'husayn',abbas:'abbas',kadhimiya:'kazim',mashhad:'rida',samarra:'askari',baqi:'hasan',medina:'muhammad',kaaba:'ismail',kufa:'muslim',zaynab:'zaynab',ruqayya:'ruqayya',qom:'masuma',hebron:'ibrahim',sinai:'musa',mualla:'khadija',uhud:'hamza',jamkaran:'mahdi'};
// Why a photo is on a profile, when it is not simply the resting place.
const WHY={fatima:'She lived beside this mosque and spoke in it',musa:'The mountain traditionally linked with his call',mahdi:'A mosque dedicated to him',ismail:'He built it with his father and rests beside it',hajar:'She settled here with her baby',muslim:'He rests beside this mosque',awn:'Martyred at Karbala',muhammadj:'Martyred at Karbala'};
