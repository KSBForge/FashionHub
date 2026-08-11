orders = {
    "FH24581": "Shipped",
    "FH24582": "Processing",
    "FH24583": "Delivered"
}

def shop_products():
    print("🛍️ Great! Let's go shopping!")

    print("1. 👔 Men's Clothing")
    print("2. 👗 Women's Clothing")
    print("3. 👖 Bottom Wear")
    print("4. 👜 Fashion Accessories")

    category = input("👉 Choose a category: ")

    if category == "1":
        print("👔 Great! You selected Men's Clothing.")

    elif category == "2":
        print("👗 Great! You selected Women's Clothing.")

    elif category == "3":
        print("👖 Great! You selected Bottom Wear.")

    elif category == "4":
        print("👜 Great! You selected Fashion Accessories.")

    else:
        print("❌ Invalid category.")

def product_recommendations():

    print("\n⭐ Product Recommendations")
    print("1. 👔 Men")
    print("2. 👗 Women")

    customer_type = input("👉 Who are you shopping for? ")

    if customer_type == "1":

        print("\n🎯 What's the occasion?")
        print("1. Casual")
        print("2. Office")
        print("3. Party")
        print("4. Gym")
        print("5. Travel")

        occasion = input("👉 Choose an occasion: ")

        print("\n💰 What's your budget?")
        print("1. Under ₹1000")
        print("2. ₹1000–₹2000")
        print("3. Above ₹2000")

        budget = input("👉 Choose your budget: ")

        if occasion == "1" and budget == "1":
            print("\n✨ Recommended for you:")
            print("👕 Oversized Cotton T-Shirt – ₹799")
            print("👖 Slim Fit Jeans – ₹999")
            print("👟 White Sneakers – ₹899")

        elif occasion == "2" and budget == "1":
            print("\n✨ Recommended for you:")
            print("👔 Casual Formal Shirt – ₹899")
            print("👖 Formal Trousers – ₹999")

        else:
            print("\n✨ We have several great options for you!")
            print("Please check our latest collection.")

    elif customer_type == "2":

        print("\n👗 Great! Let's find something for you.")
        print("1. Casual")
        print("2. Office")
        print("3. Party")

        occasion = input("👉 Choose an occasion: ")

        print("\n✨ We'll recommend products based on your choice.")

    else:
        print("❌ Invalid choice.")

while True:
    print("========================================")
    print("       👋 Welcome to FashionHub")
    print("========================================")

    print("1. 🛍️ Shop Products")
    print("2. ⭐ Product Recommendations")
    print("3. 📦 Track My Order")
    print("4. 🚚 Shipping Information")
    print("5. 🔄 Returns & Exchanges")
    print("6. 💳 Payment Methods")
    print("7. 👤 Customer Support")
    print("8. 📏 Size Guide")
    print("9. 🎁 Offers & Discounts")
    print("10. ❓ FAQs")
    print("11. ❌ Exit")

    choice = input("👉 Choose an option: ")

    if choice == "1":
        shop_products()

    elif choice == "2":
        product_recommendations()

    elif choice == "3":
        order_id = input("📦 Enter your order number: ")

        if order_id in orders:
            print(f"\n📦 Order Status: {orders[order_id]}")

            if orders[order_id] == "Shipped":
                print("🚚 Estimated Delivery: 2-3 Business Days")

            elif orders[order_id] == "Processing":
                 print("⏳ Your order is being prepared.")

            elif orders[order_id] == "Delivered":
                 print("✅ Your order has been delivered.")

        else:
            print("❌ Order not found.")

    elif choice == "11":
        print("👋 Thank you for visiting FashionHub!")
        break       

else:
    print("❌ Invalid option.")