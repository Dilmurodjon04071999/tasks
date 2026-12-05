from core.hub import NotifyHub


def run_menu() -> None:
    hub = NotifyHub()

    while True:
        print("\n========= NotifyHub =========")
        print("1. Bildirishnoma yuborish")
        print("2. Tarix")
        print("3. Statistika")
        print("4. Tarqatma shablonlari")
        print("0. Chiqish")

        choice = input("> ").strip()

        if choice == "1":
            try:
                notif_type = input("Tur (alert / reminder / promo): ").strip()
                locale = input("Til (uz / ru / en): ").strip()
                channel_name = input("Kanal (console / file / telegram / sms): ").strip()
                recipient_input = input("Qabul qiluvchi (ism yoki guruh): ").strip()
                text = input("Matn: ").strip()
                dec_input = input("Qo'shimchalar (timestamp, signature, encrypt, urgent): ").strip()
                decorators = [d.strip() for d in dec_input.split(",")] if dec_input else []

                recipient = hub.resolve_recipient(recipient_input)
                ok_count, total_count = hub.send(
                    notif_type=notif_type,
                    locale=locale,
                    channel_name=channel_name,
                    recipient=recipient,
                    text=text,
                    decorators=decorators,
                )
                print(f"✅ Yuborildi: {total_count} tadan {ok_count} tasi")
            except Exception as exc:
                print(f"❌ Xatolik: {exc}")

        elif choice == "2":
            hub.show_history()

        elif choice == "3":
            hub.show_stats()

        elif choice == "4":
            print("\n--- Tarqatma shablonlari (Prototype) ---")
            for idx, (key, proto) in enumerate(hub.templates.items(), start=1):
                print(f"{idx}. [{key}] {proto.title} ({proto.notif_type}, {proto.locale}, {proto.channel_name}): {proto.text}")

            use_tmpl = input("Shablon kalitini kiriting (yoki Enter bilan ortga qayting): ").strip()
            if use_tmpl:
                try:
                    target = input("Qabul qiluvchi (ism yoki guruh): ").strip()
                    new_txt = input("Yangi matn (o'zgartirmaslik uchun Enter bosing): ").strip()
                    ok_count, total_count = hub.send_from_prototype(
                        template_key=use_tmpl,
                        recipient_query=target,
                        custom_text=new_txt if new_txt else None,
                    )
                    print(f"✅ Yuborildi: {total_count} tadan {ok_count} tasi")
                except Exception as exc:
                    print(f"❌ Xatolik: {exc}")

        elif choice == "0":
            print("Dastur yakunlandi.")
            break
        else:
            print("Noto'g'ri tanlov, qayta urinib ko'ring.")


if __name__ == "__main__":
    run_menu()