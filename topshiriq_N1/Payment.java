public class Payment {
    public void makePayment(double amount) {
        System.out.println("💳 To'lov muvaffaqiyatli amalga oshirildi: $" + amount);
    }

    public void refundPayment(double amount) {
        System.out.println("💸 To'lov mijoz hisobiga qaytarildi: $" + amount);
    }
}