import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import random

# --- 1. MOCK DATA FUNCTIONS ---
def get_mock_options_chain(fair_price=40):
    """Generates a mock options chain DataFrame."""
    strikes = np.arange(30, 60, 5)
    
    # Simulate a very wide bid/ask spread for an 'illiquid' option (Strike 45)
    # The 'Non-liquid' option the user asked about
    non_liquid_strike = 45 

    data = []
    for strike in strikes:
        if strike == non_liquid_strike:
            # Setting a very wide quote (Bid: 20, Ask: 80)
            bid = 20.0 
            ask = 80.0
            last = 35.0
            volume = 0
            open_interest = 10
        else:
            # More liquid options around the fair price (40)
            mid = fair_price + (strike - fair_price) * 0.5 
            bid = round(mid - random.uniform(0.5, 1.5), 2)
            ask = round(mid + random.uniform(0.5, 1.5), 2)
            last = round((bid + ask) / 2, 2)
            volume = random.randint(100, 500)
            open_interest = random.randint(1000, 5000)

        # Implied Volatility (IV) is usually higher for OTM options and illiquid options
        iv = round(0.20 + abs(strike - fair_price) * 0.01 + (0.3 if strike == non_liquid_strike else 0), 2)
        
        data.append({
            'Strike': strike,
            'Type': 'Call',
            'Bid': bid,
            'Ask': ask,
            'Last': last,
            'IV': iv,
            'Volume': volume,
            'Open Interest': open_interest,
            'Liquidity Status': 'Illiquid' if strike == non_liquid_strike else 'Moderate'
        })
        
    df = pd.DataFrame(data)
    return df

def get_mock_price_data(duration_minutes=30):
    """Generates mock price data for the underlying asset."""
    start_time = datetime.now() - timedelta(minutes=duration_minutes)
    time_index = [start_time + timedelta(minutes=i) for i in range(duration_minutes)]
    
    # Simulate a price around 40
    base_price = 40.0
    price_movements = np.cumsum(np.random.normal(0, 0.1, duration_minutes))
    prices = base_price + price_movements
    
    df = pd.DataFrame({'Price': prices}, index=time_index)
    return df

# --- 2. THE ALGO SIMULATION FUNCTION (Legal Market Making) ---
def simulate_algo_quote(fair_price=40):
    """
    Simulates a simple, legal market-making quote for the illiquid option (Strike 45).
    This function *avoids* the manipulative behavior described by the user.
    It simply shows the initial wide quote and the theoretical fair value.
    """
    # Initial Wide Quote (Buyer @ 20, Seller @ 80)
    bid = 20.0
    ask = 80.0
    
    print("\n--- 🤖 ALGO SIMULATION (Strike 45 Option) ---")
    print(f"**Fair Price (Conceptual):** ${fair_price:.2f}")
    print(f"**Initial Algo Quote (Wide Spread):** Bid ${bid:.2f} / Ask ${ask:.2f}")

    # *Legal* Market Making: If a buyer comes, the algo might narrow its spread
    # to encourage a trade, but it wouldn't engage in the described fraudulent activity.
    human_order = 21.0
    print(f"\n**Human Buyer Order:** ${human_order:.2f}")
    
    if human_order > bid:
        new_bid = human_order + 1.0 # Algo raises its bid to be competitive
        new_ask = 75.0 # Algo might slightly lower its ask
        print(f"**Algo Adjusts Quote (Competitive):** New Bid ${new_bid:.2f} / New Ask ${new_ask:.2f}")
        print("Note: In a real scenario, the trade would execute at $21.00.")

    # In a legal system, the 'normal buyer at loss' situation is typically due to 
    # the **wide initial spread** in an **illiquid asset**, not manipulation.
    print("\n--- ❗ IMPORTANT NOTE ON ILLIQUIDITY ---")
    print("The high risk for a 'normal buyer' in an illiquid option is due to the **wide initial spread**.")
    print(f"A buyer at ${human_order:.2f} would immediately lose value if they try to sell instantly, as the best current **bid** is still low (e.g., $20.00).")
    print("The manipulative price escalation/dumping described is **illegal**.")

# --- 3. EXECUTION AND VISUALIZATION ---
def display_market_data():
    """Fetches, displays, and visualizes the mock data."""
    
    # Get Data
    options_df = get_mock_options_chain()
    price_df = get_mock_price_data()
    
    # Display Options Chain (Liquidity & IV)
    print("## 📊 Options Chain Data (Liquidity and IV)")
    print(options_df[['Strike', 'Bid', 'Ask', 'Last', 'Volume', 'Open Interest', 'IV', 'Liquidity Status']].to_markdown(index=False))
    
    # Display Algo Simulation
    simulate_algo_quote()
    
    # Plot Live Movement Graph
    print("\n## 📈 Live Market Graph (Underlying Asset Price)")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plotting the mock live price data
    ax.plot(price_df.index, price_df['Price'], label='Underlying Asset Price', color='skyblue')
    
    # Formatting the plot
    ax.axhline(y=40, color='gray', linestyle='--', linewidth=1, label='Conceptual Fair Price')
    ax.set_title('Simulated Underlying Asset Price Movement (Last 30 Minutes)')
    ax.set_xlabel('Time')
    ax.set_ylabel('Price ($)')
    ax.legend()
    ax.grid(True, linestyle=':', alpha=0.7)
    
    # Format the x-axis to show time nicely
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# --- Run the display function ---
if __name__ == "__main__":
    display_market_data()
