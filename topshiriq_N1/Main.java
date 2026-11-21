public class Main {
    public static void main(String[] args) {
        // Foydalanuvchi faqat TravelFacade bilan ishlaydi
        TravelFacade travelFacade = new TravelFacade();

        String destination = "Toshkent - Dubay";
        String hotel = "Atlantis The Palm";
        double price = 1200.0;

        // 1. Sayohatni bron qilish
        travelFacade.bookTravel(destination, hotel, price);

        // 2. Sayohatni bekor qilish
        travelFacade.cancelTravel(destination, hotel, price);
    }
}