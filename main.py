import json
import datetime
import time
import os
from datetime import timedelta


class VNRVJIETStationeryApp:
    def __init__(self):
        self.cart = []
        self.user_details = {}
        self.pdf_uploads = []
        self.inventory = {
            "Black Pen": 50,
            "Blue Pen": 50,
            "Pencil (HB)": 40,
            "Eraser": 30,
            "Sharpener": 25,
            "A4 Record Paper (100 sheets)": 200,
            "Notebook (192 pages)": 100,
            "Long Notebook": 80,
            "Gel Pen (Black)": 35,
            "Gel Pen (Blue)": 35,
            "Highlighter": 20,
            "Stapler": 15,
            "Stapler Pins (50 pcs)": 25,
            "Scale (15cm)": 20,
            "Glue Stick": 18
        }
        self.prices = {
            "Black Pen": 15,
            "Blue Pen": 15,
            "Pencil (HB)": 10,
            "Eraser": 8,
            "Sharpener": 12,
            "A4 Record Paper (100 sheets)": 120,
            "Notebook (192 pages)": 75,
            "Long Notebook": 90,
            "Gel Pen (Black)": 20,
            "Gel Pen (Blue)": 20,
            "Highlighter": 25,
            "Stapler": 45,
            "Stapler Pins (50 pcs)": 30,
            "Scale (15cm)": 12,
            "Glue Stick": 18
        }

        # Delivery Agents with Phone Numbers
        self.delivery_agents = [
            {"name": "Ravi Kumar", "phone": "9391234567", "area": "Block A,B,C,D"},
            {"name": "Priya Sharma", "phone": "9845678901", "area": "Block E,F,G,H"},
            {"name": "Arun Reddy", "phone": "9012345678", "area": "Block I,J,K,L"},
            {"name": "Sneha Patel", "phone": "9398765432", "area": "Hostels & Labs"},
            {"name": "Vikram Singh", "phone": "9704455667", "area": "Admin & Library"}
        ]
        self.current_agent_index = 0
        self.order_counter = 1

    def display_header(self):
        print("\n" + "🔥"*50)
        print(" 🎓 VNRVJIET STATIONERY INSTANT DELIVERY 🎓")
        print(" 💰 CASH ON DELIVERY | PDF Printing | Campus Service")
        print(" 📞 Delivery Agent Contact Available")
        print("🔥"*50)

    def get_user_details(self):
        print("\n👤 STUDENT REGISTRATION")
        print("-"*35)
        self.user_details = {
            "name": input(" 🎓 Full Name: ").strip(),
            "roll_no": input(" 🆔 Roll Number: ").strip().upper(),
            "phone": input(" 📱 WhatsApp/Phone: ").strip(),
            "branch": input(" 🏫 Branch (ex: CSE, ECE): ").strip().upper(),
            "classroom": input(" 📍 Classroom/Location: ").strip()
        }
        print(f"\n✅ Registered Successfully!")
        print(f"   👤 {self.user_details['name']} | {self.user_details['roll_no']}")

    def upload_pdf(self):
        print("\n📄 PDF PRINTING SERVICE")
        print("🖨️ B/W: ₹2/page | Color: ₹5/page")
        print("-"*40)

        pdf_filename = input("📂 Enter PDF filename/path: ").strip()
        if pdf_filename:
            try:
                pages = int(input("📃 Number of pages to print: "))
                print_type = input("🎨 B/W (b) or Color (c)? ").lower()

                if print_type == 'c':
                    price_per_page = 5
                    print_type_display = "COLOR"
                else:
                    price_per_page = 2
                    print_type_display = "B/W"

                total_cost = pages * price_per_page
                pdf_order = {
                    "type": "PDF_PRINT",
                    "filename": pdf_filename,
                    "pages": pages,
                    "print_type": print_type_display,
                    "cost": total_cost
                }
                self.pdf_uploads.append(pdf_order)
                self.cart.append(pdf_order)
                print(f"✅ Added: {pages} {print_type_display} pages = ₹{total_cost}")
            except:
                print("❌ Invalid input!")
        else:
            print("❌ No PDF filename entered!")

    def display_inventory(self):
        print("\n📦 COMPLETE STATIONERY LIST")
        print("-"*60)
        for i, (item, price) in enumerate(self.prices.items(), 1):
            stock = self.inventory.get(item, 0)
            status = "✅" if stock > 0 else "❌"
            print(f"{i:2d}. {item:<30} ₹{price:4d} | {status} Stock:{stock:2d}")

        print(f"{len(self.prices)+1:2d}. 📄 Upload PDF for Printing")
        print("-"*60)

    def add_to_cart(self):
        while True:
            self.display_inventory()
            try:
                choice = int(input("\n➕ Select item (0=Done): "))

                if choice == 0:
                    break

                if choice == len(self.prices) + 1:
                    self.upload_pdf()
                    continue

                items_list = list(self.inventory.keys())

                if 1 <= choice <= len(items_list):
                    item = items_list[choice-1]
                    if self.inventory[item] > 0:
                        qty = int(input(f"   Quantity for '{item}': "))
                        if 1 <= qty <= self.inventory[item]:
                            self.cart.append({
                                "type": "ITEM",
                                "item": item,
                                "qty": qty,
                                "price_per_unit": self.prices[item]
                            })
                            self.inventory[item] -= qty
                            print(f"✅ Added {qty}x {item}")
                        else:
                            print("❌ Quantity exceeds stock!")
                    else:
                        print("❌ Out of stock!")
                else:
                    print("❌ Invalid selection!")
            except:
                print("❌ Invalid input!")

    def display_cart(self):
        if not self.cart:
            print("\n🛒 Your cart is empty!")
            return 0

        print("\n🛒 YOUR SHOPPING CART")
        print("="*75)
        total_amount = 0

        for i, item_data in enumerate(self.cart, 1):
            if item_data["type"] == "PDF_PRINT":
                print(f"{i:2d}. 📄 {item_data['filename']}")
                print(f"      {item_data['pages']} {item_data['print_type']} pages = "
                      f"₹{item_data['cost']}")
                total_amount += item_data['cost']
            else:
                subtotal = item_data["qty"] * item_data["price_per_unit"]
                print(f"{i:2d}. {item_data['item']:<32} x{item_data['qty']:2d}")
                print(f"      ₹{item_data['price_per_unit']:2d}/ea = ₹{subtotal:4d}")
                total_amount += subtotal

        print("="*75)
        print(f"💰 TOTAL AMOUNT (Cash on Delivery): ₹{total_amount}")
        print("📌 No advance payment required!")
        return total_amount

    def assign_delivery_agent(self, classroom_location):
        # Rotate agents for load balancing
        agent = self.delivery_agents[self.current_agent_index]
        self.current_agent_index = (self.current_agent_index + 1) % len(self.delivery_agents)
        return agent

    def calculate_delivery_time(self, total_amount, classroom):
        now = datetime.datetime.now()
        base_minutes = 20

        # Adjust based on location and order size
        if any(word in classroom.lower() for word in ['hostel', 'pg', 'outside']):
            base_minutes += 10
        if total_amount > 500:
            base_minutes += 15

        delivery_time = now + timedelta(minutes=base_minutes)
        return base_minutes, delivery_time

    def place_order(self):
        total = self.display_cart()
        if total == 0:
            return False

        # Assign delivery agent
        agent = self.assign_delivery_agent(self.user_details['classroom'])
        minutes, delivery_time = self.calculate_delivery_time(total, self.user_details['classroom'])

        order_id = f"VNR{self.order_counter:04d}"
        self.order_counter += 1

        print("\n" + " 🎯 FINAL ORDER SUMMARY".center(85, "⭐"))
        print(f"🆔 ORDER ID: {order_id}")
        print(f"👤 Student: {self.user_details['name']} ({self.user_details['roll_no']})")
        print(f"📱 Contact: {self.user_details['phone']}")
        print(f"🏫 Branch: {self.user_details['branch']}")
        print(f"📍 Location: {self.user_details['classroom']}")
        print()
        print(f"🚴 DELIVERY AGENT: {agent['name']}")
        print(f"📞 AGENT PHONE: {agent['phone']}")
        print(f"🌐 Covers: {agent['area']}")
        print()
        print(f"⏱️ ESTIMATED DELIVERY: {minutes} minutes")
        print(f"🕐 Expected: {delivery_time.strftime('%I:%M %p')}")
        print()
        print(f"💰 TOTAL: ₹{total} (CASH ON DELIVERY)")
        print("🖐️ Pay cash to delivery agent!")

        confirm = input("\n✅ CONFIRM ORDER? (YES/NO): ").upper()
        if confirm == "YES":
            # Save order
            order_data = {
                "order_id": order_id,
                "timestamp": datetime.datetime.now().isoformat(),
                "user_details": self.user_details,
                "agent_details": agent,
                "delivery_minutes": minutes,
                "expected_time": delivery_time.isoformat(),
                "cart": self.cart,
                "total_amount": total,
                "payment_method": "CASH_ON_DELIVERY"
            }

            filename = f"vnr_order_{order_id}.json"
            with open(filename, 'w') as f:
                json.dump(order_data, f, indent=2)

            print("\n" + " 🎉 ORDER CONFIRMED SUCCESSFULLY! 🎉".center(85, "⭐"))
            print(f"🆔 Order ID: {order_id}")
            print(f"📱 Call Agent: {agent['phone']} for updates")
            print(f"💾 Order saved: {filename}")
            print("\n🚀 Delivery agent notified! Wait for your items!")

            return True
        return False

    def run(self):
        self.display_header()
        self.get_user_details()

        print("\n🎓 Happy Shopping VNRVJIETian!")

        while True:
            print("\n📋 MAIN MENU")
            print("1. 🛒 Add Items to Cart")
            print("2. 📜 View Cart & Total")
            print("3. ✅ Place Order (Cash on Delivery)")
            print("4. 🚪 Exit App")
            print("-"*35)

            choice = input("🎯 Select: ").strip()

            if choice == '1':
                self.add_to_cart()
            elif choice == '2':
                self.display_cart()
            elif choice == '3':
                if self.place_order():
                    break
            elif choice == '4':
                print("\n🙏 Thank you for using VNRVJIET Stationery!")
                break
            else:
                print("❌ Invalid option! Try again.")

        print("\n🎓 VNRVJIET - Delivered with Pride!")
        print("✨ Made for VNRVJIET students by VNRVJIET student")


# 🔥 RUN THE APP 🔥
if __name__ == "__main__":
    app = VNRVJIETStationeryApp()
    app.run()