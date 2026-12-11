import yfinance as yf

etf = yf.Ticker("SXR8.DE")
preco_atual = etf.fast_info["last_price"]
print(f"Preço atual de 1 cota do S&P 500: {preco_atual:.2f} €")

taxa_mensal = (1 + 0.08) ** (1 / 12) - 1
saldo = 0  # Vamos simular tudo em Dólares ($)

for idade in range(14, 45):
  if idade < 18:
    aporte = 11  # ~10 €/mês hoje na Espanha
  elif idade < 22:
    aporte = 1000  # Estágios de verão (Internships) na faculdade nos EUA
  else:
    aporte = 4500  # Engenheiro Python/IA trabalhando nos EUA

  for mes in range(12):
    saldo = (saldo + aporte) * (1 + taxa_mensal)

  if saldo >= 1_000_000:
    print(
        f"META BATIDA NOS EUA! Você chega a ${saldo:,.2f} aos {idade} anos!"
    )
    break

