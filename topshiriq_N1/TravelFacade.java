public class TravelFacade {
    private FlightBooking flightBooking;
    private HotelBooking hotelBooking;
    private Payment payment;

    public TravelFacade() {
        this.flightBooking = new FlightBooking();
        this.hotelBooking = new HotelBooking();
        this.payment = new Payment();
    }

    // Sayohatni to'liq bron qilish metodi
    public void bookTravel(String destination, String hotelName, double amount) {
        System.out.println("=== SAYOHATNI BRON QILISH BOSHLANDI ===");
        flightBooking.bookFlight(destination);
        hotelBooking.bookHotel(hotelName);
        payment.makePayment(amount);
        System.out.println("✅ Sayohat muvaffaqiyatli tashkil qilindi!\n");
    }

    // Sayohatni to'liq bekor qilish metodi
    public void cancelTravel(String destination, String hotelName, double amount) {
        System.out.println("=== SAYOHATNI BEKOR QILISH BOSHLANDI ===");
        flightBooking.cancelFlight(destination);
        hotelBooking.cancelHotel(hotelName);
        payment.refundPayment(amount);
        System.out.println("⚠️ Sayohat to'liq bekor qilindi!\n");
    }
}