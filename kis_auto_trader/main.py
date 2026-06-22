from .backtest import run_sample_backtest
from .config import KISConfig
from .websocket_app import KISWebSocketStreamer


def main():
    config = KISConfig()
    print("KIS-compatible Auto Trading System")
    print("Mode:", "MOCK/SAFE" if config.mock else "LIVE KIS")
    print("No real orders are sent by this project.")

    streamer = KISWebSocketStreamer(config=config)
    ticks = streamer.run_mock_stream() if config.mock else []
    if ticks:
        print("sample realtime ticks:")
        for tick in ticks:
            print(" ", tick)

    print("put-call parity backtest:")
    for row in run_sample_backtest():
        print(row)


if __name__ == "__main__":
    main()
