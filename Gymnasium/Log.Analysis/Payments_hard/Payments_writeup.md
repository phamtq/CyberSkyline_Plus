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



## Summary
1.  

## Lessons


