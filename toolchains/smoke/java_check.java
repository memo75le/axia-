final class JavaCheck {
    public static void main(String[] args) {
        String code = "MP01";
        boolean valid = code.matches("^MP\\d{2}$");
        System.out.println("Java: " + code + " engineering-only=" + valid);
        if (!valid) throw new AssertionError(code);
    }
}
