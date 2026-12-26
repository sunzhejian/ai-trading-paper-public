from decimal import Decimal,InvalidOperation
import json
D=Decimal
def value(v):
    try:x=D(str(v))
    except InvalidOperation:raise ValueError("invalid amount")
    if not x.is_finite():raise ValueError("invalid amount")
    return x
def simulate(initial,orders,fee_rate="0.001"):
    cash=value(initial);fee=value(fee_rate);qty=D(0);receipts=[]
    if cash<0 or not 0<=fee<=1:raise ValueError("invalid initial or fee")
    for i,o in enumerate(orders,1):
        side=o.get("side");count=value(o["quantity"]);price=value(o["price"])
        if side not in {"buy","sell"} or count<=0 or count!=count.to_integral_value() or price<=0:raise ValueError("invalid demo order")
        gross=count*price;cost=(gross*fee).quantize(D(".01"))
        if (side=="buy" and cash<gross+cost) or (side=="sell" and count>qty):status="rejected"
        else:
            cash+=(-gross-cost) if side=="buy" else (gross-cost)
            qty+=count if side=="buy" else -count;status="accepted"
        receipts.append({"order":i,"status":status,"cash":str(cash),"quantity":str(qty)})
    return {"cash":str(cash),"quantity":str(qty),"receipts":receipts}
if __name__=="__main__":
    print(json.dumps(simulate("1000",[{"side":"buy","quantity":2,"price":"10"},{"side":"sell","quantity":1,"price":"11"}]),indent=2))
