# دالة بتحسب عدد كتل الجليد اللي سيحت في النفق
def count_melted_ice(tunnel):
    # حولنا النص لقائمة عشان نقدر نعدل عليه بسهولة
    tunnel = list(tunnel)
    total_melted = 0
    something_changed = True

    # نكرر لحد ما مايبقاش فيه أي جليد جديد يسيح
    while something_changed:
        something_changed = False
        melt_indices = []

        # نمشي على النفق
        for i in range(len(tunnel) - 3):
            # لو لقينا ثلاثة "_" ورا بعض
            if tunnel[i] == '_' and tunnel[i+1] == '_' and tunnel[i+2] == '_':
                # نلاقي أول "I" بعدها
                for j in range(i+3, len(tunnel)):
                    if tunnel[j] == 'I':
                        melt_indices.append(j)
                        break

        # لو لقينا أي "I" هتسيح
        if melt_indices:
            for idx in melt_indices:
                tunnel[idx] = '_'  # نسيح الجليد
            total_melted += len(melt_indices)
            something_changed = True  # نكرر العملية

    return total_melted


# تجارب بسيطة
print(count_melted_ice("I___I_I"))  # المفروض يطبع 2
print(count_melted_ice("I__I__I"))  # المفروض يطبع 0
