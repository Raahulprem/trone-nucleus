import requests

def send_api_request(input_value: str, cookies: str) -> str:
   
    url = "https://accounts.google.com/v3/signin/_/AccountsSignInUi/data/batchexecute?rpcids=V1UmUe&source-path=%2Fv3%2Fsignin%2Fidentifier&f.sid=7517099784515600113&bl=boq_identityfrontendauthuiserver_20250114.05_p0&hl=en&_reqid=255516&rt=c"
    headers = {
        "accept": "*/*",
        "accept-language": "en-US,en;q=0.9",
        "content-type": "application/x-www-form-urlencoded;charset=UTF-8",
        "cookie": cookies,
        "origin": "https://accounts.google.com",
        "referer": "https://accounts.google.com/",
        "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    }
    payload = (
        f'f.req=%5B%5B%5B%22V1UmUe%22%2C%22%5Bnull%2C%5C%22{input_value}%5C%22%2C1%2Cnull%2Cnull%2C1%2C1%2Cnull%2Cnull%2C'
        '%5C%22S909391377%3A1737280515582980%5C%22%2Cnull%2Cnull%2Cnull%2Cnull%2Cnull%2Cnull%2Cnull%2Cnull%2C'
        '%5Bnull%2Cnull%2Cnull%2Cnull%2C%5C%22https%3A%2F%2Fwww.google.com%3Fhl%3Den-US%5C%22%5D%2Cnull%2C%5C%22%5C%22%2C%5C%22IN%5C%22'
    )

    # Send the POST request
    response = requests.post(url, headers=headers, data=payload)

    # Return the response text
    return response.text


# Example usage
if __name__ == "__main__":
    # Provide the input and your session cookies
    input_value = "raahulprem16"  # Replace with the dynamic input
    session_cookies = "ACCOUNT_CHOOSER=AFx_qI7QEBKe9LaucBD2c4bF9d66I66kQjDN4fVxUr-xEOScVAMnWmNGTXmzakw3XNRV5ApR4vmGysqYIYI7qRT4vRKrBVwLEPhob2WfTpR5bYIhqIojzZ65nF8J3Febxfkfg2d1jGXmWAR3uwZGX3E4JyPaeL45JwJrwv1iiltyC2s4dnxcFsChpxUZNzoZnFEzgSF6aVjpESgQXdWviGcufFJFrxCKwA; LSOLH=AH+1Ng0AnsAM2j5WEiG+mUoaAygZCZ2Ck44R7KJaxULF2G/tV/37I6b+wKkCQI/iH+2PCX8J/pZ9:_SVI_EOH-hta7x4oDGBAiP01BRURIZl9xTkpxSUM1VlkwOXNnV2RhTVJtRGJwTFUtVFhEM0h5RkY3QjlURnl0VW1yTmhwZkhWWUhyYzJsRQ_:28921446:9c93; OTZ=7900057_34_34__34_; AEC=AZ6Zc-X9WRQhDHG8WZ7LTHpisrZmODeISKr6hgUCKIHmQPUOb_oL6xZcFZg; SID=g.a000sggSTfchIsmZookVQHrBy3VrZKmBtchn0kLip2wxHZfRYQPz86aX1p2B4GhYRff-rd_FcQACgYKAcASARMSFQHGX2MiZYIArdwubLKFwH3ECpN3jhoVAUF8yKq1e_Vy-r14PknffNhApuy-0076; __Secure-1PSID=g.a000sggSTfchIsmZookVQHrBy3VrZKmBtchn0kLip2wxHZfRYQPzCG3O2mkyVO422ujNfR3NFQACgYKARsSARMSFQHGX2MiQzWgBJC6bbimNP94GVF93hoVAUF8yKrjCRkKP77Q4I6N8cT3OBPh0076; __Secure-3PSID=g.a000sggSTfchIsmZookVQHrBy3VrZKmBtchn0kLip2wxHZfRYQPz2sm7OAV3i2MlSwBMuCJOyAACgYKAe4SARMSFQHGX2Mi3zCGiFz7pnZTKQIrRingsRoVAUF8yKr3mIkjQGtX5zYvXlPHRc-e0076; HSID=ABkKBU0i7HrE39ku6; SSID=AOYhzGHt60iFqBCJF; APISID=KmToNoeGN_epciOE/AFJomq7qq9RpiL9KI; SAPISID=oeukw5lBTNxDDoCi/A7hOKJbqLbSeqJ7GA; __Secure-1PAPISID=oeukw5lBTNxDDoCi/A7hOKJbqLbSeqJ7GA; __Secure-3PAPISID=oeukw5lBTNxDDoCi/A7hOKJbqLbSeqJ7GA; LSID=o.calendar.google.com|o.meet.google.com|s.IN|s.youtube:g.a000sggSTYnhQMOWynUvmIHaD9nKg8kcmA_71k_EHklFNYmNZ6_q_YlaqOXIE9cjJQbdISv0QgACgYKAT4SARMSFQHGX2MiKBsopE_2p9t0-jxHusnpjxoVAUF8yKqif-iD8MbHOdEZcb5Bgfrv0076; __Host-1PLSID=o.calendar.google.com|o.meet.google.com|s.IN|s.youtube:g.a000sggSTYnhQMOWynUvmIHaD9nKg8kcmA_71k_EHklFNYmNZ6_qpqa13cqUMiEw-P5mez0tkQACgYKAbkSARMSFQHGX2Miz69H5BhgrLuQ3T4RyqdDNBoVAUF8yKqGrXIHuEd-ANaCtgllHJm20076; __Host-3PLSID=o.calendar.google.com|o.meet.google.com|s.IN|s.youtube:g.a000sggSTYnhQMOWynUvmIHaD9nKg8kcmA_71k_EHklFNYmNZ6_qsb4qE5zJVSFV2AJGMKf2RgACgYKAXASARMSFQHGX2MiNnqIeWeNn0mrUXP5t5xLyRoVAUF8yKpGowoD7zS1VnsfvZxDKnFs0076; __Host-GAPS=1:rVGb30jqixg6O6-8hdHDLqYOHyMY7iukoxSPKoThs6fWfxj3yNU6RvpnOAyIyXQBt3EkKDM9lOGcz6CN5ArjQ0isWtKp_A:M7-lxXrX5ltR8BKt; NID=520=L2uqIqcD2vElGyll9J7-_pyMXIh1GZPXtzhK-AKYOtrSXLPeE4Cu-KMVI2-sLaRdfy2LG3Vskx7wxvfSXANHfw_y0cJSA9sOQpF4qcNDbtgegWzY37GtAgtC2dlMwfFU9lRCDex_hmPviqeRKtDvNT-izYsfatNQfA8sHzPj1LGOo2lV0eLez9f6NN7qlYDEVAEWq96ZkoQD1FvSgrTtEeI14Fr7jotEJx8BR22vamjNYbFZD5M12itmx0ku1n56N0PriY5HEJ3oqREPF2xTPkGSdGZcObczB0oim6PLjn3y9Nxv-wy9oHKfQ9nIz4t28jP0AIf9Cxc0n9sRzZN4Pkfj8v5aLEEs4dF8CM5WW07B_G4PK1TtrWwjtVtoajyObcZIoy8W48stF7KuiFlbcgV21KOC8Ca8SDPGM-YvS9TCOjO2IID-ZIcmUYZGWbvp_wC5FhO96lHxNXciJd_rnYAUG30_lPwHQFqJEY_tXONuqo8215hE4Ia8_1tsTg034jqPtLxQk4CaC1T7ieIhhVK3jb36FxmJFOQxrWt2Tgaf3POPc7i_4qdcDaCe43zwPWDVIIgxyhxWbSIpLGSj1pFbLU2RR1fzobW5RwuFCTC9ZjkNLGQiFie8bzUX9KT8KchpnDznbQ3Vq8E604C-PQRext-b6YkNOvpe3A5loB3PSLGESTZwst7Z2fwW4fhBwhhIXWjMrFNx8_sZGhzIk-953CjhvLtKCSAKv1Cdqp7919EGHesYOrdYyAV7egCDVsGxOW_Q-l5YJi9hCrGPk_5IjmjO6opzM7A5qY7MWcDi3yTDYvlWTxx4XleZ4l97kfeV7pDdhizfqhzoI1yAARSlNcmdNBl70KDSOWehal2_1XCJ-vVqg4WjHx8UBPCIbfDdGGSk7e2bk18xXDIyVTeIDwQXjRAMFrqIh_GGhoWL_4vzr8C16gZAD-_vvPCbHQ--kFVV8OFJULLksUS2M_J1vZ5M98u314P09AmJdFdE7UUSdg2zJRJrkqvwQTAhpsjx2PbsrrHd9CXhewDcKBGFwL2haDjAsHWJQRMTe3PAvDA7d_ojPBq48oD89Iv5wnbjQn7xeaOmpguGRzqxjfnDwIXtaV7ZwnrT1aN6miAXTFVpO1FAbeOGOXLQcujSL1C5mH2VB_7l0K4PJ-xbeVJxevOxyILplw; __Secure-1PSIDTS=sidts-CjEBmiPuTSHeHpEl051Yhd__RqoNXM4-4TevwaVcBfqs1bGVQy1uV4owtUizbrcvcuiOEAA; __Secure-3PSIDTS=sidts-CjEBmiPuTSHeHpEl051Yhd__RqoNXM4-4TevwaVcBfqs1bGVQy1uV4owtUizbrcvcuiOEAA; SIDCC=AKEyXzWjaADQwNzLh9_CsulFnUrl0Hwc9ANTnqmIsuxG00RT83NuxMAy6O_0gl9Lh9joNzT_Umg; __Secure-1PSIDCC=AKEyXzVRlZj722_oku1vTJIJfUomA42yGOg9VgboOA2js5MFhP-xXt2Cy2kW0aut7Wre7DAVRP1y; __Secure-3PSIDCC=AKEyXzVq5Ng4PpG7Kga_qmIcFW0AzgJx3sPnuUedMkfNZdMH3lyDQL_yZMP-pAVzDHHbRTbiDK8"  # Replace with your actual cookies

    # Call the function and print the response
    response = send_api_request(input_value, session_cookies)
    print(response)
