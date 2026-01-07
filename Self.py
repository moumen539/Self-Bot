import discord
from discord.ext import commands
import asyncio
import random
import os

# إعداد البوت ببرفيكس $
bot = commands.Bot(command_prefix='$', self_bot=True, help_command=None)

# --- دالة قراءة الرسائل من الملف ---
def load_messages():
    file_path = "messages.txt"
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            msgs = [line.strip() for line in f.readlines() if line.strip()]
            return msgs if msgs else ["Killer_EX9 is here!"]
    return ["Killer_EX9 is here!"]

# --- دالة قراءة أسماء المجموعات من الملف ---
def load_group_names():
    file_path = "names.txt"
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            names = [line.strip() for line in f.readlines() if line.strip()]
            return names if names else ["Killer_EX9 Group"]
    else:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("Killer_EX9 Name1\nKiller_EX9 Name2")
        return ["Killer_EX9 Name1", "Killer_EX9 Name2"]

saved_messages = load_messages()
running_processes = {}

@bot.event
async def on_ready():
    print(f'\n' + '='*30)
    print(f'Logged in as: {bot.user.name}')
    print(f'Status: Bilal / Killer_EX9 is Active')
    print(f'Prefix: $')
    print('='*30 + '\n')

# --- أمر المساعدة (Help) ---
@bot.command(name="help")
async def help_command(ctx):
    await ctx.message.delete()
    current_msgs = load_messages()
    current_names = load_group_names()
    help_text = f"""
**Created by Killer_EX9 (Bilal)**

`$keep` → سبام بالرسائل المحفوظة (عشوائي)
`$keep2` → سبام بالرسائل المحفوظة (بالترتيب)
`$name` → تغيير اسم القروب بسرعة (تلقائي)
`$keep @user` → سبام مع منشن
`$keepbig @user` → سبام مع منشن (كبير #)
`$spam <word>` → تكرار الكلمة 20 مرة
`$clear <number>` → حذف رسائلك (الأقصى 100)
`$avatar @user` → صورة المستخدم
`$banner @user` → بنر المستخدم
`$close-all-dm` → إغلاق كل المحادثات الخاصة
`$leave-all-groups` → الخروج من كل الجروبات
`$bc <message>` → إرسال رسالة لكل الذين في الخاص
`$stop` → إيقاف أي عملية شغالة
`$r` → عرض هذه الرسالة

**الإعدادات الحالية:**
• الرسائل المحفوظة: `{len(current_msgs)}`
• أسماء القروبات الجاهزة: `{len(current_names)}`

**جميع الحقوق محفوظة © Killer_EX9**
    """
    await ctx.send(help_text)

# --- ميزة تغيير اسم القروب ---
@bot.command()
async def name(ctx):
    await ctx.message.delete()
    if not isinstance(ctx.channel, discord.GroupChannel):
        await ctx.send("⚠️ هذا الأمر يعمل داخل مجموعات الخاص فقط!", delete_after=3)
        return
    
    running_processes[ctx.channel.id] = True
    group_names = load_group_names()
    
    print(f"[*] Started changing group name in: {ctx.channel.name}")
    
    while running_processes.get(ctx.channel.id):
        for g_name in group_names:
            if not running_processes.get(ctx.channel.id): break
            try:
                await ctx.channel.edit(name=g_name)
                await asyncio.sleep(1.5)
            except:
                await asyncio.sleep(10)

# --- أوامر السبام (Keep) ---
@bot.command()
async def keep(ctx, member: discord.Member = None):
    await ctx.message.delete()
    running_processes[ctx.channel.id] = True
    msgs = load_messages()
    while running_processes.get(ctx.channel.id):
        msg = random.choice(msgs)
        content = f"{member.mention} {msg}" if member else msg
        await ctx.send(content)
        await asyncio.sleep(1)

@bot.command()
async def keep2(ctx):
    await ctx.message.delete()
    running_processes[ctx.channel.id] = True
    msgs = load_messages()
    while running_processes.get(ctx.channel.id):
        for msg in msgs:
            if not running_processes.get(ctx.channel.id): break
            await ctx.send(msg)
            await asyncio.sleep(1)

@bot.command()
async def keepbig(ctx, member: discord.Member):
    await ctx.message.delete()
    running_processes[ctx.channel.id] = True
    msgs = load_messages()
    while running_processes.get(ctx.channel.id):
        msg = random.choice(msgs)
        await ctx.send(f"# {member.mention} {msg}")
        await asyncio.sleep(1.2)

@bot.command()
async def spam(ctx, *, word):
    await ctx.message.delete()
    for i in range(20):
        await ctx.send(word)
        await asyncio.sleep(0.8)

# --- أوامر الإدارة ---
@bot.command()
async def clear(ctx, limit: int = 100):
    await ctx.message.delete()
    async for message in ctx.channel.history(limit=limit):
        if message.author == bot.user:
            try:
                await message.delete()
                await asyncio.sleep(0.5)
            except: pass

@bot.command(name="close-all-dm")
async def close_all_dm(ctx):
    await ctx.message.delete()
    for channel in bot.private_channels:
        if isinstance(channel, discord.DMChannel):
            try:
                await channel.close()
                await asyncio.sleep(0.5)
            except: continue

@bot.command(name="leave-all-groups")
async def leave_all_groups(ctx):
    await ctx.message.delete()
    for group in bot.private_channels:
        if isinstance(group, discord.GroupChannel):
            try:
                await group.leave()
                await asyncio.sleep(0.5)
            except: continue

# --- أوامر المعلومات ---
@bot.command()
async def avatar(ctx, member: discord.User = None):
    await ctx.message.delete()
    member = member or ctx.author
    await ctx.send(member.avatar_url)

@bot.command()
async def banner(ctx, member: discord.User = None):
    await ctx.message.delete()
    member = member or ctx.author
    user = await bot.fetch_user(member.id)
    if user.banner: await ctx.send(user.banner_url)
    else: await ctx.send("لا يوجد بنر.")

@bot.command()
async def bc(ctx, *, message):
    await ctx.message.delete()
    for channel in bot.private_channels:
        try:
            await channel.send(message)
            await asyncio.sleep(1.5)
        except: continue

@bot.command()
async def stop(ctx):
    await ctx.message.delete()
    running_processes[ctx.channel.id] = False
    await ctx.send("**🛑 تم إيقاف جميع العمليات.**", delete_after=5)

@bot.command()
async def r(ctx):
    await help_command(ctx)

# --- طلب التوكن عند التشغيل ---
print("\033[91m" + "="*50)
print("      ⚔️ Killer_EX9 SELF-BOT MANAGER ⚔️")
print("="*50 + "\033[0m")
TOKEN = input("\033[96m[?] Please Enter Your Account Token: \033[0m").strip()

if not TOKEN:
    print("\033[91m[!] Error: You didn't enter a token. Exiting...\033[0m")
else:
    try:
        bot.run(TOKEN)
    except Exception as e:
        print(f"\033[91m[!] Login Failed: {e}\033[0m")
