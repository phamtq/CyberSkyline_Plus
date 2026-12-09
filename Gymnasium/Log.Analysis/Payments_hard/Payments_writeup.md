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
**Pending...**

![Still working on the challenge](images/pending.gif)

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

To double check that we have extracted the correct information, we're going to pipe this result into `sort` and `uniq`. If the values are uniquw, then it should show only 1's in the first column.

```bash

```

## Summary
1.  

## Lessons


