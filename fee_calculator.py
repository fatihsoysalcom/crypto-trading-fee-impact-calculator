def calculate_breakeven(entry_price, amount, maker_fee_pct, taker_fee_pct, withdrawal_fee):
    """
    Calculates the true break-even price and net profit after accounting 
    for entry (taker), exit (maker/taker), and network withdrawal fees.
    """
    # Entry cost
    entry_fee = (entry_price * amount) * (taker_fee_pct / 100)
    total_invested_fiat = (entry_price * amount) + entry_fee
    
    # Assume we sell at the same entry price to find the drag
    exit_fee = (entry_price * amount) * (maker_fee_pct / 100)
    
    # Total fees in fiat terms (rough estimate before price movement)
    total_fees = entry_fee + exit_fee + (withdrawal_fee * entry_price)
    
    # True breakeven price calculation
    # We need the asset price to rise enough to cover all transaction overheads
    net_tokens = amount
    breakeven_price = (total_invested_fiat + (withdrawal_fee * entry_price) + (net_tokens * entry_price * (maker_fee_pct / 100))) / amount
    
    return total_invested_fiat, total_fees, breakeven_price

if __name__ == "__main__":
    # Example Scenario: Trading a volatile altcoin
    entry_price = 100.0  # USD
    amount = 10.0        # Number of tokens bought
    taker_fee_pct = 0.075 # Standard exchange taker fee %
    maker_fee_pct = 0.075 # Standard exchange maker fee %
    withdrawal_fee = 0.5  # Tokens lost on withdrawal network fee

    print(========================================)
    print(  CRIPTO KOMISYON VE MALIYET HESAPLAYICI  )
    print(========================================)
    
    invested, fees, breakeven = calculate_breakeven(
        entry_price, amount, taker_fee_pct, maker_fee_pct, withdrawal_fee
    )

    print(f"Initial Asset Price : ${entry_price:.2f}")
    print(f"Tokens Purchased    : {amount}")
    print(f"Total Capital Spent : ${invested:.2f}")
    print(f"Estimated Total Fee : ${fees:.2f}")
    print(f"----------------------------------------")
    print(f"True Break-Even     : ${breakeven:.2f}")
    
    markup_pct = ((breakeven - entry_price) / entry_price) * 100
    print(f"Required Price Jump : %{markup_pct:.2f} just to break even!\n")
