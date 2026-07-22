import yfinance as yf
import matplotlib.pyplot as plt
import streamlit as st
from datetime import date, timedelta
import math

st.title("Stock Market Research")
st.caption("By: Alice Doan")


def getStock(stockname, starting, ending, moneyInv): #year-month-day
    stock = yf.download(stockname, start = starting, end = ending)
    if stock.empty:
        st.error("No stock data found. Check the ticker and dates.") # error when enter invalid stock
        return
    stk = yf.Ticker(stockname)
    fullname = (stk.info["longName"])

    highest = stock["High"].max().item()
    lowest = stock["Low"].min().item()
    current = stock["Close"].iloc[-1].item()
    priceChange = (stock["Close"].iloc[-1] - stock["Close"].iloc[0])
    percentageChange = round(((priceChange/stock["Close"].iloc[0]) * 100), 2).item()
    meanVol = stock["Volume"].mean().item()
    st.write( 
        "Highest price ($): ", round(highest,2),
        "\n\n Lowest price ($): ", round(lowest,2),
        "\n\n Current price ($): ", round(current,2),
        "\n\n Percentage change (%): ", percentageChange,
        "\n\n Mean volume: ", round(meanVol,0)
    ) # write informations about stock during a period of time



    # Choose which graph to show
    graph = "Close"

    # Buttons
    col1, col2 = st.columns(2)

    with col2:
        if st.button("Volume", key="volume"):
            graph = "Volume"

    with col1:
        if st.button("Close Price", key="close"):
            graph = "Close"

    # Draw the graph
    fig, ax = plt.subplots()

    if graph == "Close":
        ax.plot(stock.index, stock["Close"])
        ax.set_title(fullname)
        ax.set_xlabel("Date")

        if stockname == "BTC-GBP":
            ax.set_ylabel("Price (£)")
        else:
            ax.set_ylabel("Stock price per share ($)")

    else:
        ax.plot(stock.index, stock["Volume"])
        ax.set_title(fullname)
        ax.set_xlabel("Date")
        ax.set_ylabel("Volume")

    st.pyplot(fig)


    #calculating the final amount of money after investing
    if percentageChange > 0: #amount increased
        percentageChange = (percentageChange/100) + 1
        interest = moneyInv * percentageChange
        moneyInv += interest
        st.write(
            "You earned: $", round(interest,2),
            "\n\n Your total amount is: $", round(moneyInv,2)
        )
    else:
        percentageChange = abs(percentageChange)
        percentageChange = (percentageChange/100)
        interest = moneyInv * percentageChange
        moneyInv -= interest
        st.write(
            "You lost: $", round(interest,2),
            "\n\n Your final amount is: $", round(moneyInv,2)
        )
    
    #extra info
    st.caption(stk.info.get("sector", "N/A"))
    st.caption(stk.info["website"])

    


#Get stock calling
market = st.text_input("Enter ticker: ")
startingDate = st.date_input(
    "Start Date",
    value=date.today() - timedelta(days=365)
)
endingDate = st.date_input(
    "End Date",
    value=date.today()
)
invested = st.number_input("Enter the amount of money you invested ($): ")

if "searched" not in st.session_state: #so when search graph would all
    st.session_state.searched = False

if st.button("Search"):
    st.session_state.searched = True

if st.session_state.searched:

    if not market:
        st.error("Please enter a ticker symbol.")

    elif startingDate >= endingDate:
        st.error("The end date must be after the start date.")

    else:
        getStock(
            market.upper().strip(),
            startingDate,
            endingDate,
            invested
        )
