from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, ReplyKeyboardRemove

import database as db
import excel_utils
from keyboards import get_class_keyboard, get_phone_keyboard
from states import Registration

router = Router()

WELCOME_TEXT = (
    "🎓 <b>Nova International AI School</b> ro'yxatdan o'tish uchun xush kelibsiz!\n\n"
    "Farzandingizning ma'lumotlarini kiriting!"
)


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(WELCOME_TEXT)
    await message.answer(
        "Boshlash uchun telefon raqamingizni yuboring 👇",
        reply_markup=get_phone_keyboard(),
    )
    await state.set_state(Registration.waiting_for_phone)


@router.message(Registration.waiting_for_phone, F.contact)
async def process_phone(message: Message, state: FSMContext) -> None:
    contact = message.contact

    # Faqat foydalanuvchining o'z raqami qabul qilinadi (boshqa odam kontakti emas)
    if contact.user_id != message.from_user.id:
        await message.answer("Iltimos, ❗️ faqat o'zingizning telefon raqamingizni yuboring.")
        return

    await state.update_data(phone=contact.phone_number)
    await message.answer(
        "Farzandingizning ismini kiriting:",
        reply_markup=ReplyKeyboardRemove(),
    )
    await state.set_state(Registration.waiting_for_ism)


@router.message(Registration.waiting_for_phone)
async def phone_invalid(message: Message) -> None:
    await message.answer(
        "Iltimos, pastdagi <b>«📱 Telefon raqamni yuborish»</b> tugmasi orqali yuboring 👇",
        reply_markup=get_phone_keyboard(),
    )


@router.message(Registration.waiting_for_ism, F.text)
async def process_ism(message: Message, state: FSMContext) -> None:
    ism = message.text.strip()
    if len(ism) < 2:
        await message.answer("Iltimos, to'g'ri ism kiriting.")
        return

    await state.update_data(ism=ism)
    await message.answer("Farzandingizning familiyasini kiriting:")
    await state.set_state(Registration.waiting_for_familiya)


@router.message(Registration.waiting_for_ism)
async def ism_invalid(message: Message) -> None:
    await message.answer("Iltimos, ismni matn ko'rinishida kiriting.")


@router.message(Registration.waiting_for_familiya, F.text)
async def process_familiya(message: Message, state: FSMContext) -> None:
    familiya = message.text.strip()
    if len(familiya) < 2:
        await message.answer("Iltimos, to'g'ri familiya kiriting.")
        return

    await state.update_data(familiya=familiya)
    await message.answer(
        "Farzandingiz nechanchi sinfda o'qiydi? 👇",
        reply_markup=get_class_keyboard(),
    )
    await state.set_state(Registration.waiting_for_sinf)


@router.message(Registration.waiting_for_familiya)
async def familiya_invalid(message: Message) -> None:
    await message.answer("Iltimos, familiyani matn ko'rinishida kiriting.")


@router.callback_query(Registration.waiting_for_sinf, F.data.startswith("sinf_"))
async def process_sinf(callback: CallbackQuery, state: FSMContext) -> None:
    sinf = callback.data.split("_")[1]
    await state.update_data(sinf=sinf)

    await callback.message.edit_text(f"🏫 Sinf: {sinf}-sinf ✅")
    await callback.message.answer("Yashash manzilingizni kiriting. (Tuman, Shahar)")
    await callback.answer()
    await state.set_state(Registration.waiting_for_manzil)


@router.message(Registration.waiting_for_manzil, F.text)
async def process_manzil(message: Message, state: FSMContext) -> None:
    manzil = message.text.strip()
    if len(manzil) < 2:
        await message.answer("Iltimos, to'g'ri manzil kiriting. (Tuman, Shahar)")
        return

    data = await state.update_data(manzil=manzil)

    reg_date, reg_time = await db.add_student(
        telegram_id=message.from_user.id,
        phone=data["phone"],
        ism=data["ism"],
        familiya=data["familiya"],
        sinf=data["sinf"],
        manzil=manzil,
    )

    excel_utils.add_registration(
        telegram_id=message.from_user.id,
        phone=data["phone"],
        ism=data["ism"],
        familiya=data["familiya"],
        sinf=data["sinf"],
        manzil=manzil,
        reg_date=reg_date,
        reg_time=reg_time,
    )

    await message.answer(
        "✅ <b>Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!</b>\n\n"
        f"👤 Ism: {data['ism']}\n"
        f"👤 Familiya: {data['familiya']}\n"
        f"📞 Telefon: {data['phone']}\n"
        f"🏫 Sinf: {data['sinf']}-sinf\n"
        f"🏠 Manzil: {manzil}\n\n"
        "Tez orada operatorlarimiz siz bilan bog'lanadi. Rahmat! 🙏"
    )
    await state.clear()


@router.message(Registration.waiting_for_manzil)
async def manzil_invalid(message: Message) -> None:
    await message.answer("Iltimos, manzilni matn ko'rinishida kiriting. (Tuman, Shahar)")
