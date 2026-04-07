def login(state, lframe, cframe):
    if state.get():
        lframe.pack_forget()
        cframe.pack(fill="x", pady=(0,10))
    else:
        lframe.pack_forget()
        lframe.pack(fill="x", pady=(0,10))