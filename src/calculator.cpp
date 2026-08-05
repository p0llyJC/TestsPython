extern "C" {
    int add(int a, int b) {
        return a + b;
    }

    int divide(int a, int b) {
        if (b == 0) return -1; // Código de erro customizado para divisão por zero
        return a / b;
    }

    int is_valid_discount(int price, int discount) {
        // Validação de regra de negócio (desconto deve estar entre 0% e 100% para um preço maior que 0)
        if (price <= 0 || discount < 0 || discount > 100) return 0;
        return 1;
    }
}