#!/usr/bin/env python3
# Epícàlyús - Telegram Mass Reporter
# API: 31485120 / f69773e0d5965c2bf751b4775fb7ebfe

import os, sys, asyncio, random, time
from telethon import TelegramClient
from telethon.errors import FloodWaitError
from telethon.tl.functions.messages import ReportRequest
from telethon.tl.types import InputReportReasonSpam

# YOUR API
API_ID = 31485120
API_HASH = "f69773e0d5965c2bf751b4775fb7ebfe"

class EpicReporter:
    def __init__(self):
        self.client = None
        self.phone = None
    
    async def login(self):
        """Login to Telegram"""
        print("\n📱 LOGIN TO TELEGRAM")
        print("="*40)
        
        self.phone = input("Enter phone (+62xxx): ").strip()
        if not self.phone.startswith('+'): 
            self.phone = '+' + self.phone
        
        session_file = f"session_{self.phone.replace('+', '')}.session"
        self.client = TelegramClient(session_file, API_ID, API_HASH)
        
        await self.client.connect()
        if not await self.client.is_user_authorized():
            print("📤 Sending OTP...")
            await self.client.send_code_request(self.phone)
            code = input("📱 Enter 5-digit OTP: ").strip()
            await self.client.sign_in(self.phone, code)
        
        print("✅ Login successful!")
        return True
    
    async def report_target(self):
        """Report a target"""
        print("\n🎯 TARGET SETUP")
        print("="*40)
        
        target = input("Target (@username or link): ").strip()
        
        try:
            count = int(input("Number of reports (1-50): ").strip())
        except:
            count = 30
        
        try:
            delay = int(input("Delay seconds (60-120): ").strip())
        except:
            delay = 60
        
        print(f"\n🚨 Starting report: {target}")
        print(f"📊 Reports: {count}")
        print(f"⏱️  Delay: {delay}s")
        print("\n[!] Starting in 5 seconds...")
        time.sleep(5)
        
        # Get entity
        entity = await self.client.get_entity(target)
        
        # Start reporting
        success = 0
        for i in range(1, count + 1):
            try:
                await self.client(ReportRequest(
                    peer=entity,
                    reason=InputReportReasonSpam(),
                    message="Reported via Epic"
                ))
                success += 1
                print(f"[{i}/{count}] ✓ Report sent")
                
                if i < count:
                    # Countdown
                    for remaining in range(delay, 0, -1):
                        if remaining % 30 == 0 or remaining <= 5:
                            print(f"   [{remaining}s]", end=' ', flush=True)
                        time.sleep(1)
                    print()
                    
            except FloodWaitError as e:
                print(f"[!] Flood wait: {e.seconds}s")
                time.sleep(e.seconds)
            except Exception as e:
                print(f"[!] Error: {str(e)[:50]}")
                time.sleep(10)
        
        print(f"\n✅ Finished! {success}/{count} reports sent")
        if success >= 30:
            print("🎯 Target likely to be banned in 24-48h")
    
    async def menu(self):
        """Main menu"""
        while True:
            print("\n" + "="*50)
            print("🤖 EPÍCÀLYÚS - TELEGRAM REPORTER")
            print("="*50)
            print("1. Login Account")
            print("2. Report Target")
            print("3. Exit")
            print("="*50)
            
            choice = input("\nSelect (1-3): ").strip()
            
            if choice == "1":
                await self.login()
            elif choice == "2":
                if self.client:
                    await self.report_target()
                else:
                    print("❌ Please login first!")
            elif choice == "3":
                if self.client:
                    await self.client.disconnect()
                print("\n👋 Goodbye!")
                sys.exit(0)

# Run the bot
async def main():
    reporter = EpicReporter()
    await reporter.menu()

if __name__ == "__main__":
    print("\n🤖 Loading Epícàlyús...")
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  Stopped by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
