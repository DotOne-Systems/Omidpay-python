Quickstart
==========

Sync client
------------
.. code-block:: python

   import omidpay
   from omidpay.models.enums import TransactionType
   from omidpay import OmidPayClient

   config = omidpay.OmidPayConfig(
       username="your username",
       password="your password",
       merchant_id="your merchant id",
    )

   with OmidPayClient(config=config) as client:
       response = client.transactions.generate_token_with_no_sign(
           trans_type=TransactionType.GOODS,
           reserve_num="reserve number",
           amount="100000",
           redirect_url="https://example.com/return",
           terminal_id="terminal id",
       )

       token = response.token
       if token:
           client.transactions.verify_merchant_transaction(
               token=token,
               ref_num="reference number",
           )

Async client
------------

.. code-block:: python

   import asyncio

   import omidpay
   from omidpay.models.enums import TransactionType
   from omidpay import AsyncOmidPayClient

   async def main() -> None:
       config = omidpay.OmidPayConfig(
           username="your username",
           password="your password",
           merchant_id="your merchant id",
       )

       async with AsyncOmidPayClient(config=config) as client:
           response = await client.transactions.generate_token_with_no_sign(
               trans_type=TransactionType.GOODS,
               reserve_num="reserve number",
               amount="100000",
               redirect_url="https://example.com/return",
               terminal_id="terminal id",
           )

           token = response.token
           if token:
               await client.transactions.verify_merchant_transaction(
                   token=token,
                   ref_num="reference number",
               )

   asyncio.run(main())
