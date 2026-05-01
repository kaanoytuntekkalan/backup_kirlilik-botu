import discord
from discord.ext import commands
import os
import requests
import random
import datetime

intents = discord.Intents.default() # varsayılan ayrıcalıklar belirlendi
intents.message_content = True # ayrıcalıkların içerisindeki mesaj içeriğine erişme özelliği aktifleştirildi

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event 
async def on_ready(): 
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def waste_types(ctx): 
     await ctx.send("Hava Kirliliği, " \
    "Su Kirliliği, " \
    "Toprak (Arazi) Kirliliği, " \
    "Gürültü Kirliliği, " \
    "Işık  Kirliliği," \
    "Radyoaktif Kirlilik," \
    "Plastik ve Katı Atık Kirliliği")
     
@bot.command()
async def what_is_recycle(ctx): 
    await ctx.send("Geri dönüşüm, atıkların fiziksel veya kimyasal işlemlerden geçirilerek ikincil ham maddeye dönüştürülüp tekrar üretim sürecine dahil edilmesi işlemi olarak tanımlanır. ")

@bot.command()
async def which_material_recyclable(ctx):
    await ctx.send(" Kağıt: Gazete, karton, ofis kağıtları yeniden ham madde olarak kullanılabilir. " \
    "Plastik: PET şişeler, ambalaj atıkları farklı ürünlerde tekrar değerlendirilebilir. " \
    "Cam: Şişe ve kavanozlar kırılmadan tekrar üretimde kullanılabilir. " \
    "Metal: Alüminyum kutular ve demir malzemeler eritilerek yeniden kullanılabilir. " \
    "Elektronik atıklar: Kullanılmayan elektronik cihazlar parçalarına ayrılarak geri kazanılır. " \
    "Organik atıklar: Yemek atıkları ve bahçe atıkları kompost yapılarak toprağa geri kazandırılabilir." )

daily_tasks = [
    "Alışverişe çıkmadan önce bir liste oluştur, sadece eksikleri al",
    "Kullanılmış yağları bir kavanozda biriktir ve atık toplama noktasına götür.",
    "Okumadığın bültenlerden aboneliğini iptal et ve gereksiz e-postaları sil.",
    "Şarjın dolunca kabloyu prizden çek ve ışıkları açık odaların ışıklarını kapa.",
    "Dişini fırçalarken musluğu kapat, sadece çalkalarken veya ellerini yıkarken aç.",
    "Çantana bir bez çanta ve bir matara at; 'tek kullanımlık' plastiklere veda et."
]

@bot.command()
async def random_task(ctx):
    mesaj = random.choice(daily_tasks)
    await ctx.send(mesaj)

bot.run("bot token")
