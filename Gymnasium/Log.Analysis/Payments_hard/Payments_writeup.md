# [Cyber Skyline Plus - Gymnasium] : Payments

## Challenge
A payment transaction log was compromised in a data breach. Help us determine what information was stolen.

_Q1 - 15 points_

How many transactions are contained in the log?
	
_Q2 - 40 points_

What is the transaction ID of the largest purchase made in the log?
	
_Q3 - 45 points_

Which state made the greatest number of purchases?

[Download File](files/payments.log)


## Status
**Complete!**

![Finished the challenge!](images/slayed.gif)

## Approach
A brief look at the log file makes it apparent that it comes from a system using the PayPal API for transactions. We may need to look into the documentation for this API if we're unable to get that information from the log itself.

Since there's a lot of information to parse through and because log entries are added from top of the file to the bottom, we can use the `head` command to step through each of the entries without the distraction of the other lines in the file. 

Unlike some other Log Analysis challenges we've covered before where each line was its own thing, this case might be the case where they're grouped together. Because the challenge asks about transactions, it might be handy to know when one complete transaction begins and when another starts.

Given that, let's look at just one line first:

```bash
$ head -1 payments.log
PPAPIService: Request: <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:ns="urn:ebay:api:PayPalAPI" xmlns:ebl="urn:ebay:apis:eBLBaseComponents" xmlns:cc="urn:ebay:apis:CoreComponentTypes" xmlns:ed="urn:ebay:apis:EnhancedDataTypes" ><soapenv:Header><ns:RequesterCredentials><ebl:Credentials><ebl:Username>sobhagya-facilitator_api1.outlook.com</ebl:Username><ebl:Password>PDR9FTWWU6FDBNKY</ebl:Password><ebl:Signature>ANGx9fhOMuIxwcbkuUqPMh-9L15RAO6JJD8BDCZSxcx8nbBWeDOIbzW1</ebl:Signature></ebl:Credentials></ns:RequesterCredentials></soapenv:Header><soapenv:Body><ns:DoDirectPaymentReq><ns:DoDirectPaymentRequest><ebl:DoDirectPaymentRequestDetails><ebl:PaymentAction>Sale</ebl:PaymentAction><ebl:PaymentDetails><ebl:OrderTotal currencyID="USD">932.56</ebl:OrderTotal><ebl:ButtonSource>PayPal_SDK</ebl:ButtonSource><ebl:ShipToAddress><ebl:Name>Zion Reichel</ebl:Name><ebl:Street1>13912 Dibbert Common</ebl:Street1><ebl:CityName>West Marcellus</ebl:CityName><ebl:StateOrProvince>MD</ebl:StateOrProvince><ebl:Country>US</ebl:Country><ebl:PostalCode>95843</ebl:PostalCode></ebl:ShipToAddress></ebl:PaymentDetails><ebl:CreditCard><ebl:CreditCardType>Visa</ebl:CreditCardType><ebl:CreditCardLastFourDigits>5076</ebl:CreditCardLastFourDigits><ebl:ExpMonth>10</ebl:ExpMonth><ebl:ExpYear>2019</ebl:ExpYear><ebl:CardOwner><ebl:PayerName><ebl:FirstName>Zion</ebl:FirstName><ebl:LastName>Reichel</ebl:LastName></ebl:PayerName><ebl:PayerCountry>US</ebl:PayerCountry><ebl:Address><ebl:Name>Zion Reichel</ebl:Name><ebl:Street1>13912 Dibbert Common</ebl:Street1><ebl:CityName>West Marcellus</ebl:CityName><ebl:StateOrProvince>MD</ebl:StateOrProvince><ebl:Country>US</ebl:Country><ebl:PostalCode>95843</ebl:PostalCode></ebl:Address></ebl:CardOwner><ebl:CVV2>720</ebl:CVV2></ebl:CreditCard></ebl:DoDirectPaymentRequestDetails><ebl:Version>117.0</ebl:Version></ns:DoDirectPaymentRequest></ns:DoDirectPaymentReq></soapenv:Body></soapenv:Envelope>
```

Even though this is just the first line in the file, there's a lot in it! Let's see what we can pick apart given the goals for the challenge.

We can see in the file that there's information for `<ebl:OrderTotal currencyID="USD">932.56</ebl:OrderTotal>` which looks like the total for a particular order. Something like `<ebl:Signature>ANGx9fhOMuIxwcbkuUqPMh-9L15RAO6JJD8BDCZSxcx8nbBWeDOIbzW1</ebl:Signature>` might be it's transaction ID. The `<ebl:StateOrProvince>MD</ebl:StateOrProvince>` field shows what state or province it came from. So we might be able to use some Linux commandline tools to extract just these bits of information.

If taking a look at this information is still overwhelming, you could use an online XML viewer such as [this site](https://xml.onlineviewer.net/) to view the data in a more formatted view. Import the log file and click on the "Format" button on the left-hand side options.

And in doing so, we find that our previous guess of the `<ebl:Signature>` tag was not correct and that there's one specifically called `<TransactionID>`. So it's worth using a tool to "beautify" the information. And that let's us table Q1.

**Q1** _How many transactions are contained in the log?_

One of more handy tools to extract information from a log is `awk` and `sed`. Think of it as `grep` on steroids. In this case, we're going to use `sed` to find all occurrences of the `<TransactionID` and `</TransactionID>` and display the contents for the tag. 

```bash
$ sed -n 's/.*<TransactionID>\(.*\)<\/TransactionID>.*/\1/p' payments.log
```

That gives us the (truncated) results below:

```bash
0420ea19-6af6-483b-852a-cd600c9fab44
e8272ec6-682a-4e55-9cab-2eb9ac55c45e
b713c8c3-e0b8-4120-a010-831d4838fd41
3f95f0db-3473-49fd-a2c0-a107d9c9758f
6fe83e0a-e647-4290-87ec-e569f025212b
9823c990-0060-4a6e-90df-c64f192d396a
88dc291b-087c-4091-bc5a-1c6b13f024cd
a82fc230-8ecb-4045-ad1d-580d9f3dad51
29be055b-dcb7-4b73-9789-4f734334ace7
b5ed46dd-aa02-4b19-8a19-79150fcf66bd
3a271edd-2d4a-4d94-8ff4-c885ce15e608
35522d91-6fd2-427b-a3e9-7560430a27c8
501c55ff-2375-4a80-847d-12508badc526
dc74fb0b-2323-4834-a76b-021eaacb123a
5f16ec50-cdb3-4761-8311-ee5b8779233b
bff4601e-4d3b-4d88-b0cc-56c2cb9964b0
f2262e29-dcf8-4f76-971a-9dfe8132db4f
...
```

To double check that we have extracted the correct information, we're going to pipe this result into `sort` and `uniq`. If the values are unique, then it should show only 1's in the first column.

```bash
$ sed -n 's/.*<TransactionID>\(.*\)<\/TransactionID>.*/\1/p' payments.log | sort | uniq -c
      1 0420ea19-6af6-483b-852a-cd600c9fab44
      1 06e0fa81-5301-4edf-9438-cd8d6d303219
      1 07f32766-4891-4835-9f9c-8e07b9564408
      1 08110f37-7078-4488-93d5-127a5185f8a8
      1 0c277a22-0208-4ebc-bfdb-a63b3658c0f4
      1 0c61e0d0-9553-433f-b9b3-731f1361729c
      1 0c71cef8-32c8-4c1d-b502-ecf9e6f0a0e5
      1 0d25b392-db88-4cd8-b9a2-b8a37882922c
      1 150e4dcf-4b8e-4e5c-9ed2-4965a5906165
      1 153b4e4b-d540-4359-b9bb-e702124e8d8b
      1 18e43964-09f3-4c3c-83d5-ae14206350e5
      1 1929f640-5325-4a21-9096-8159a83b0fbf
      1 1a118cd5-f786-445c-b0e0-402a8520a538
      1 1a4abfcd-7cf3-472a-ba3a-9ea8840556f2
      1 1aae120e-8be7-4de5-905c-1c6dca3cae57
      1 1b700fbb-0770-432c-aada-78e43d0ec729
      1 1c892f47-e8a2-4f89-90a6-604527f95308
      1 1d331532-ac7b-41bd-adeb-e8ac4a6f05e1
      1 1e9170e4-e264-4a82-88f4-6da4ef2f134b
      1 1f3b4391-d524-4fea-bbff-f6580a086451
      1 21f20f7c-93bd-400e-881d-fa9e8356da84
      1 22584583-64da-4ba7-89e6-c31b0e04ca9b
      1 294af0ea-f803-4921-a5db-f1e656c689da
      1 29be055b-dcb7-4b73-9789-4f734334ace7
      1 2b131620-058c-4ccc-9a98-67ff64a599d8
      1 2c9ad0b5-9a8a-497f-83a1-8bb46fd74bd3
...
```

And that's indeed what we get. Our next step is to count how many of these unique `TransactionID` there are. Luckily there's a Linux commandline tool to help with that, `wc`.

```bash
$ sed -n 's/.*<TransactionID>\(.*\)<\/TransactionID>.*/\1/p' payments.log | wc -l
192
```

Popping that into the answer for Q1 shows us we're correct!

**Q2** _What is the transaction ID of the largest purchase made in the log?_

Let's see if we can use the same approach as we did for Q1 using `sed` except using `<ebl:OrderTotal currencyID="USD>`.

```bash
$ sed -n 's/.*<ebl:OrderTotal currencyID="USD">\(.*\)<\/ebl:OrderTotal>.*/\1/p' payments.log  | sort -n
...
969.6
969.79
974.61
979.57
993.33
996.76
998.6
```

So it looks like $998.60 is the largest purchase made. Now all we have to do is figure out what `TransactionID` is associated with this one. Since it's not on the same line as where the  `998.6` appears, we can't use `grep`. 

Let's head back to our XML Online Viewer web app we used earlier to "beautify" things and search for `998.6`. The next chunk of information (Line 6185 of the beautified output) shows a `TransactionID` of `3a4da8c8-6934-4655-9ec5-335ab4540a2b`. And putting in that answer for Q2 shows us we're correct!

**Q3** _Which state made the greatest number of purchases?_

Again, let's use our newly learned `sed` skill and see if we can use it answer the question.

```bash
$ sed -n 's/.*<ebl:StateOrProvince>\(.*\)<\/ebl:StateOrProvince>.*/\1/p' payments.log | sort | uniq -c | sort -n
...
      6 ND
      6 TX
      7 CO
      7 NV
      8 MA
```

That gives us 8 transactions for Massachusetts. And popping that in for our answer completes the entire challenge!

## Summary
1. Survey the first line of the log to get familiar with its format.
2. Use a XML viewer to further make sense of the data.
3. Use the power of `sed` to make extracting information easier.
4. Combine it with other Linux commandline tools to further enhance the data extraction.

## Lessons
Using `sed` to more advance data extraction. The format for it is:
```
sed -n 's/.*<Tag>\(.*\)<\/Tag>.*/\1/p' file
```

Handy to keep it written down in a text file so that you can copy and paste it and then change `Tag` to whatever the tag is.

In terms of good security practices, there's many ways to approach this. The first one would be not to include so much information in the log or require the API to not require that much information. Minimizing it to just transaction ID, amount, and status might be a good approach.

Another thing that could be done is to never have the CVV number in the log. In fact, PCI DSS rules forbid keeping the security code after authorization even if it's been encrypted.