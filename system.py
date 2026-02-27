
import json

def structure_score(data):
    score = 0
    
    if data.get("BullDiv"): score += 20
    if data.get("MACD_Cross"): score += 20
    if data.get("DoubleBottom"): score += 20
    
    rsi = data.get("RSI", 0)
    if 40 <= rsi <= 60:
        score += 20
        
    if data.get("VolumeIncrease"):
        score += 20
        
    return score

def profit_weight(data):
    weight = 0
    
    intraday = data.get("IntradayGain", 0)
    close_gap = data.get("CloseToHighGap", 100)
    volume_growth = data.get("VolumeGrowth", 0)
    
    if intraday >= 4:
        weight += 10
    if intraday >= 6:
        weight += 15
        
    if close_gap <= 2:
        weight += 5
        
    if volume_growth >= 10:
        weight += 5
        
    return weight

def total_score(data):
    return structure_score(data) + profit_weight(data)

if __name__ == "__main__":
    with open("sample_input.json") as f:
        sample = json.load(f)
    
    score = total_score(sample)
    print("Total Score:", score)
