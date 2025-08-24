import pandas as pd
import numpy as np 
import time
import json
import os
class Orsa_calisan:
    def __init__(self):
        self.file="C:/Users/user/Documents/Visual studio code/insan_kaynakları/calisanlar.json"
    
    

    def temizle(self):
    # Windows için
        if os.name == "nt":
            os.system("cls")
        else:  
            os.system("clear")

    def json_cevir(self,seçim):
        with open(self.file,"r",encoding="utf-8") as calisanlar:
            elemanlar=json.load(calisanlar)
        if seçim=="1":
            self.orsa_calisanlar(elemanlar)
        elif seçim=="2":
            self.orsa_calisan_ekle(elemanlar)
        elif seçim=="3":
            self.orsa_calisan_kaldir(elemanlar)
        elif seçim=="5":
            self.puan_güncelle(elemanlar)
    
    
    def puan_güncelle(self, elemanlar):
        self.temizle()
        print("|Orsa Çalışan Puan Güncelle|".center(100, "-"))

    # Tüm çalışanları numaralandırarak listele
        for index, calisan in enumerate(elemanlar["çalışan"]):
            print(f"{index+1}: {calisan} (Şu anki puanı: {elemanlar['puan'][index]})")

        try:
            secim = int(input("Puanını güncellemek istediğiniz çalışanın numarası: ")) - 1
            if secim < 0 or secim >= len(elemanlar["çalışan"]):
                print("Geçersiz seçim!")
                time.sleep(1)
                return

            yeni_puan = float(input(f"{elemanlar['çalışan'][secim]} için yeni puanı giriniz: "))
            elemanlar["puan"][secim] = yeni_puan  # Güncelleme yapıyoruz

        # JSON’a tekrar yaz
            with open(self.file, "w", encoding="utf-8") as f:
                json.dump(elemanlar, f, ensure_ascii=False, indent=4)

            print(f"{elemanlar['çalışan'][secim]} adlı çalışanın puanı başarıyla {yeni_puan} olarak güncellendi.")
            input("Ana menüye dönmek için herhangi bir tuşa basın...")

        except ValueError:
            print("Lütfen geçerli bir sayı giriniz!")
            time.sleep(1)
        


    def Orsa_hesap(self,seçim):
        with open(self.file,"r",encoding="utf-8") as calisanlar:
            elemanlar=json.load(calisanlar)
            df=pd.DataFrame(elemanlar)
           
            if seçim=="1": #1:Orsa çalışanları toplam maaşları.
                x=df.groupby("departman")["maaş"].sum()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="2":#2:Orsa çalışanları bölüme göre ortalama ücret.
                x=df.groupby("departman")["maaş"].mean()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="3":  # Orsa çalışanları konumlara göre ayrılma
                x = df.groupby("semt")["çalışan"].apply(list)
                os.system("cls")
                print("|Çalışanların Semtlere Göre Dağılımı|".center(100,"-"))
    
                for semt, calisanlar in x.items():
                    print(f"{semt}: {', '.join(calisanlar)}")  # listeyi tek satırda bastırıyor
                    print("-"*100)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="4":#4:Orsa çalışanları her bölümdeki en düşük maaş.\n" \
                x=df.groupby("departman")["maaş"].min()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="5":#5:Orsa çalışanları her bölüm en yüksek alınan maaş.\n" \
                x=df.groupby("departman")["maaş"].max()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="6":#6:Orsa çalışanları her bölümdeki yaş ortalaması.\n" \
                x=df.groupby("departman")["yaş"].mean()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="7":#"7:Orsa çalışanları her bölümdeki en küçük yaştaki elemanı.\n" \
                x=df.groupby("departman")["yaş"].min()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="8":#8:Orsa çalışanları her bölümdeki en büyük yaştaki elemanı.\n" \
                x=df.groupby("departman")["yaş"].max()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="9":#9:Orsa çalışanları her bölümün ortalama puanı.\n" \
                x=df.groupby("departman")["puan"].mean()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="10":#"10:Orsa çalışanları her bölümün en düşük puanlı elemanı.\n" \
                x=df.groupby("departman")["puan"].min()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="11":#"11:Orsa çalışanları her bölümün en yüksek puanlı elemanı.\n" \
                x=df.groupby("departman")["puan"].max()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="12":#"3:Orsa çalışanları departmanlara göre ayrılma.\n" \
                x=df.groupby("departman")["çalışan"].apply(list)
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="13":
                x=df.groupby("departman")["çalışan"].count()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")
            elif seçim=="14":
                x=df.groupby("semt")["çalışan"].count()
                os.system("cls")
                print(x)
                input("Devam etmek için enter tuşuna basmanız yeterlidir.")



    def orsa_calisanlar(self,calisanlar):
        self.temizle()
        calisanlar=pd.DataFrame(calisanlar)
        print("|Orsa Çalışanlar|".center(100,"-"))
        print(calisanlar)
        print("|Orsa Çalışanlar|".center(100,"-"))
        input("Herhangi bir tuşa bastığınızda ana menüye döneceksiniz.")


    def orsa_calisan_ekle(self,elemanlar):
        while True:
            self.temizle()
            print("|Orsa Çalışan Ekle|".center(100,"-"))
            devam=input("Geri dönmek isterseniz q tuşuna basıp entere basınız.")
            if devam=="q":
                print("Anamenüye aktarılıyorsunuz...")
                time.sleep(1)
                break
            else:
                name=input("yeni eleman ismi:")
                yas=int(input("yeni eleman yaşı:"))
                konum=input("yeni eleman konumu:")
                departman=input("yeni eleman departmanı:")
                maas=int(input("yeni eleman maaşı:"))
                puan=int(input("yeni eleman puanı:"))
                elemanlar["çalışan"].append(name)
                elemanlar["yaş"].append(yas)
                elemanlar["semt"].append(konum)
                elemanlar["departman"].append(departman)
                elemanlar["maaş"].append(maas)
                elemanlar["puan"].append(puan)
                with open(self.file,"w",encoding="utf-8")as f:
                    json.dump(elemanlar,f,ensure_ascii=False,indent=4)
        

        


    def orsa_calisan_kaldir(self,elemanlar):
        while True:
            self.temizle()
            print("|Orsa Çalışan Kaldır|".center(100,"-"))
            devam=input("Geri dönmek isterseniz q tuşuna basıp entere basınız.")
            if devam=="q":
                print("Anamenüye aktarılıyorsunuz...")
                time.sleep(1)
                break
            else:
                for index,calisanlar in enumerate(elemanlar["çalışan"]):
                        print(f"{index+1}:{calisanlar}")


                try:
                    secim=int(input("çıkartıcağınız elemanın numarası:"))-1
                    if (secim<0) and (secim>len(elemanlar["çalışan"])):
                        print("Geçersiz seçim!")
                        return

                except ValueError:
                    print("Lütfen geçerli bir sayı giriniz!")

                silinen=elemanlar["çalışan"][secim]
                print(f"{silinen} adlı çalışan siliniyor...")
                
                
                for key in elemanlar:
                    elemanlar[key].pop(secim)

                with open(self.file,"w",encoding="utf-8") as newdata:
                    json.dump(elemanlar,newdata,ensure_ascii=False,indent=4)
                    

                print(f"{silinen} adlı çalışan başarıyla silindi.")
                input("Ana menüye dönmek için herhangi bir tuşa basın...")







orsa=Orsa_calisan()

def Orsa_calisan_islemleri():
    while True:
        os.system("cls")
        print("|Orsa çalışanları menü|".center(100,"-"))
        print(
            "1:Orsa çalışanları her departmanın toplam maaşları.\n" \
            "2:Orsa çalışanları bölüme göre ortalama ücret.\n" \
            "3:Orsa çalışanları konumlara göre ayrılma.\n" \
            "4:Orsa çalışanları her bölümdeki en düşük maaş.\n" \
            "5:Orsa çalışanları her bölüm en yüksek alınan maaş.\n" \
            "6:Orsa çalışanları her bölümdeki yaş ortalaması.\n" \
            "7:Orsa çalışanları her bölümdeki en küçük yaştaki elemanı.\n" \
            "8:Orsa çalışanları her bölümdeki en büyük yaştaki elemanı.\n" \
            "9:Orsa çalışanları her bölümün ortalama puanı.\n" \
            "10:Orsa çalışanları her bölümün en düşük puanlı elemanı.\n" \
            "11:Orsa çalışanları her bölümün en yüksek puanlı elemanı.\n" \
            "12:Orsa çalışanları departmana göre ayrılma.\n" \
            "13:Orsa çalışanları departmanlardaki çalışan sayısı.\n" \
            "14:Orsa çalışanları semtlerdeki çalışan sayısı.\n" \
            "15:Anamenüye dön."
        )
        print("|Orsa çalışanları menü|".center(100,"-"))
        seçim=input("Seçim:")
        if seçim=="15":
            print("Anamenüye aktarılıyorsunuz..."),time.sleep(1)
            break
        elif işlem=="":
            os.system("cls")
            print("Lütfen bir seçenek seçiniz.")
            input("Devam etmek için herhangi bir tuşa basınız.") 
        else:
            if seçim=="1":
                orsa.Orsa_hesap("1")
            elif seçim=="2":
                orsa.Orsa_hesap("2")
            elif seçim=="3":
                orsa.Orsa_hesap("3")
            elif seçim=="4":
                orsa.Orsa_hesap("4")
            elif seçim=="5":
                orsa.Orsa_hesap("5")
            elif seçim=="6":
                orsa.Orsa_hesap("6")
            elif seçim=="7":
                orsa.Orsa_hesap("7")
            elif seçim=="8":
                orsa.Orsa_hesap("8")
            elif seçim=="9":
                orsa.Orsa_hesap("9")
            elif seçim=="10":
                orsa.Orsa_hesap("10")
            elif seçim=="11":
                orsa.Orsa_hesap("11")
            elif seçim=="12":
                orsa.Orsa_hesap("12")
            elif seçim=="13":
                orsa.Orsa_hesap("13")  
            elif seçim=="14":
                orsa.Orsa_hesap("14")  
            else:
                os.system("cls")
                input("Böyle bir seçenek bulunmamaktadır\n" \
                "Devam etmek için enter tuşuna basmanız yeterlidir.")







while True:
    os.system("cls")
    print("|Orsa admin menü|".center(100,"-"))
    print("Orsa çalışanlarında güncelleme yapmak için olan kodumuza hoşgeldiniz.\n" \
    "1:Orsa çalışanları yazdır.\n"
    "2:Orsa çalışan ekle.\n" \
    "3:Orsa çalışan kaldır.\n" \
    "4:Orsa çalışanları ortalamaları.\n" \
    "5:Orsa çalışan puanı güncelle.\n" \
    "6:çıkış\n" \
    "Yapıcağınız işlem nedir.       (seçenek olarak sayıları kullanmalısınız.)")
    print("|Orsa çalışanları menü|".center(100,"-"))
    işlem=input("yapılacak işlem:")
    if işlem=="6":
        break
    elif işlem=="":
        os.system("cls")
        print("Lütfen bir seçenek seçiniz.")
        input("Devam etmek için herhangi bir tuşa basınız.") 

    else:
        if işlem=="1":
            orsa.json_cevir(işlem)
        elif işlem=="2":
            orsa.json_cevir(işlem)
        elif işlem=="3":
            orsa=Orsa_calisan()
            orsa.json_cevir(işlem)
        elif işlem=="4":
            Orsa_calisan_islemleri()
        elif işlem=="5":
            orsa=Orsa_calisan()
            orsa.json_cevir(işlem)
        else:
            os.system("cls")
            print("Böyle bir seçenek bulunmamaktadır.")
            input("Devam etmek için herhangi bir tuşa basınız.")    









