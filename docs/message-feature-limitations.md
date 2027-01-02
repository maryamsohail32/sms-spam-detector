# Message feature limitations

`message_features.py` adds hand-crafted counts (length, words, URLs, phone-like
numbers, digits, exclamation marks, currency symbols and uppercase ratio) on
top of TF-IDF. These are signals, not proof that a message is spam.

- `phone_count` matches any long run of digits, spaces and hyphens, so dates,
  account numbers and order IDs can be counted as phone-like.
- `currency_count` only recognises the pound, dollar and euro symbols.
  Amounts written as "Rs 500" or "500 PKR" are missed.
- `url_count` needs an `http(s)://` or `www.` prefix, so a bare domain such
  as `example.com` is not counted.
- `uppercase_ratio` is measured over letters only, so a short message with
  one capitalised word can look more "shouty" than it is.
- Empty and `None` messages return zeroed features instead of raising, which
  keeps batch scoring simple but can hide missing input upstream.
