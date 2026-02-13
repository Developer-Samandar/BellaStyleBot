from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from database.db_helper import db
from keyboards.main_keyboard import get_main_keyboard, get_back_keyboard

# Router yaratish
router = Router()


@router.callback_query(F.data == "menu")
async def show_menu_categories(callback: CallbackQuery):
    """Menyu bo'limlarini ko'rsatish"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🍕 Pitsa", callback_data="category_pizza"),
            InlineKeyboardButton(text="🍔 Burgerlar", callback_data="category_burgers")
        ],
        [
            InlineKeyboardButton(text="🥤 Ichimliklar", callback_data="category_drinks"),
            InlineKeyboardButton(text="🛒 Savatcha", callback_data="cart")
        ],
        [
            InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back")
        ]
    ])

    await callback.message.edit_text(
        "🍽️ <b>Bo'limni tanlang:</b>",
        reply_markup=keyboard
    )
    await callback.answer()


@router.callback_query(F.data.startswith("category_"))
async def show_category_items(callback: CallbackQuery):
    """Tanlangan bo'limdagi taomlarni ko'rsatish"""
    category = callback.data.split("_")[1]
    items = db.get_menu_category(category)

    if not items:
        await callback.answer("Bu bo'limda hozircha taomlar yo'q!", show_alert=True)
        return

    # Kategoriya nomini foydalanuvchi uchun chiroyli ko'rinishda chiqarish
    category_names = {
        "pizza": "Pitsa",
        "burgers": "Burgerlar",
        "drinks": "Ichimliklar",
    }
    category_title = category_names.get(category, category.title())

    keyboard_buttons = []
    text = f"🍽️ <b>{category_title}</b>\n\n"

    for item in items:
        text += f"<b>{item['name']}</b> - ${item['price']:.2f}\n"
        text += f"<i>{item['description']}</i>\n\n"

        keyboard_buttons.append([
            InlineKeyboardButton(
                text=f"➕ {item['name']} qo'shish",
                callback_data=f"add_{item['id']}"
            )
        ])

    keyboard_buttons.append([
        InlineKeyboardButton(text="⬅️ Menyuga qaytish", callback_data="menu")
    ])

    keyboard = InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)

    await callback.message.edit_text(text, reply_markup=keyboard)
    await callback.answer()


@router.callback_query(F.data.startswith("add_"))
async def add_to_cart(callback: CallbackQuery):
    """Taomni savatchaga qo'shish"""
    item_id = int(callback.data.split("_")[1])
    item = db.get_item_by_id(item_id)

    if not item:
        await callback.answer("Taom topilmadi!", show_alert=True)
        return

    db.add_to_cart(callback.from_user.id, item_id)

    await callback.answer(f"✅ {item['name']} savatchaga qo'shildi!", show_alert=True)


@router.callback_query(F.data == "cart")
async def show_cart(callback: CallbackQuery):
    """Foydalanuvchi savatchasini ko'rsatish"""
    cart = db.get_cart(callback.from_user.id)

    if not cart["items"]:
        await callback.message.edit_text(
            "🛒 <b>Sizning savatchangiz bo'sh</b>\n\n"
            "Menyudan bir nechta taom qo'shing!",
            reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="🍽️ Menyuni ko'rish", callback_data="menu")],
                [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back")]
            ])
        )
        await callback.answer()
        return

    text = "🛒 <b>Sizning savatchangiz:</b>\n\n"
    total = 0

    for item_id, quantity in cart["items"].items():
        item = db.get_item_by_id(int(item_id))
        if item:
            item_total = item["price"] * quantity
            total += item_total
            text += f"<b>{item['name']}</b>\n"
            text += f"${item['price']:.2f} x {quantity} = ${item_total:.2f}\n\n"

    delivery_fee = db.data.get("settings", {}).get("delivery_fee", 2.50)
    text += f"<b>Oraliq summa:</b> ${total:.2f}\n"
    text += f"<b>Yetkazib berish:</b> ${delivery_fee:.2f}\n"
    text += f"<b>Jami:</b> ${total + delivery_fee:.2f}"

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Buyurtma berish", callback_data="checkout"),
            InlineKeyboardButton(text="🗑️ Savatchani tozalash", callback_data="clear_cart")
        ],
        [
            InlineKeyboardButton(text="🍽️ Yana taom qo'shish", callback_data="menu"),
            InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back")
        ]
    ])

    await callback.message.edit_text(text, reply_markup=keyboard)
    await callback.answer()


@router.callback_query(F.data == "clear_cart")
async def clear_cart(callback: CallbackQuery):
    """Savatchani tozalash"""
    db.clear_cart(callback.from_user.id)
    await callback.answer("🗑️ Savatcha tozalandi!", show_alert=True)
    await show_cart(callback)


@router.callback_query(F.data == "checkout")
async def checkout(callback: CallbackQuery):
    """Buyurtmani rasmiylashtirish"""
    cart = db.get_cart(callback.from_user.id)

    if not cart["items"]:
        await callback.answer("Savatchangiz bo'sh!", show_alert=True)
        return

    # Bu yerda to'lov tizimlari bilan integratsiya qilinishi mumkin
    # Hozircha faqat tasdiqlash xabari chiqariladi

    order_text = "🎉 <b>Buyurtmangiz qabul qilindi!</b>\n\n"
    order_text += "📞 Tez orada siz bilan bog'lanib, yetkazib berish tafsilotlarini aniqlasamiz.\n"
    order_text += "⏱️ Taxminiy yetkazib berish vaqti: 30–45 daqiqa\n\n"
    order_text += "<b>Buyurtma tarkibi:</b>\n"

    for item_id, quantity in cart["items"].items():
        item = db.get_item_by_id(int(item_id))
        if item:
            order_text += f"• {item['name']} x{quantity}\n"

    delivery_fee = db.data.get("settings", {}).get("delivery_fee", 2.50)
    order_text += f"\n<b>Jami: ${cart['total'] + delivery_fee:.2f}</b>"

    # Buyurtma qabul qilingach, savatchani tozalash
    db.clear_cart(callback.from_user.id)

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🏠 Asosiy menyu", callback_data="back")]
    ])

    await callback.message.edit_text(order_text, reply_markup=keyboard)
    await callback.answer()


@router.callback_query(F.data == "contact")
async def show_contact(callback: CallbackQuery):
    """Aloqa ma'lumotlarini ko'rsatish"""
    contact_text = """
📞 <b>Aloqa ma'lumotlari</b>

📱 Telefon: +1 (555) 123-4567
📧 Elektron pochta: info@restaurant.com
🌐 Veb-sayt: www.restaurant.com

<b>Bizni kuzating:</b>
📘 Facebook: @restaurant
📷 Instagram: @restaurant
🐦 Twitter: @restaurant
    """

    await callback.message.edit_text(
        contact_text,
        reply_markup=get_back_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data == "location")
async def show_location(callback: CallbackQuery):
    """Restoran manzilini ko'rsatish"""
    await callback.message.edit_text(
        "📍 <b>Bizning manzilimiz</b>\n\n"
        "123, Asosiy ko'cha\n"
        "Shahar markazi, 12345\n\n"
        "Biz shahar markazida joylashganmiz!",
        reply_markup=get_back_keyboard()
    )
    # Haqiqiy joylashuvni yuborish
    await callback.message.answer_location(
        latitude=40.7128,  # Haqiqiy koordinatalarga almashtiring
        longitude=-74.0060
    )
    await callback.answer()


@router.callback_query(F.data == "hours")
async def show_hours(callback: CallbackQuery):
    """Ish vaqtini ko'rsatish"""
    hours_text = """
⏰ <b>Ish vaqti</b>

<b>Dushanba – Payshanba:</b> 11:00 – 22:00
<b>Juma – Shanba:</b> 11:00 – 23:00
<b>Yakshanba:</b> 12:00 – 21:00

<b>Oshxona yopilishdan 30 daqiqa oldin ishlashni to'xtatadi</b>
    """

    await callback.message.edit_text(
        hours_text,
        reply_markup=get_back_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data == "back")
async def go_back(callback: CallbackQuery):
    """Asosiy menyuga qaytish"""
    await callback.message.edit_text(
        f"👋 Yana bir bor xush kelibsiz, {callback.from_user.full_name}!\n\n"
        f"Nima qilmoqchisiz?",
        reply_markup=get_main_keyboard()
    )
    await callback.answer()