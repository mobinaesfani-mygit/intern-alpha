##  TASK 01.4.C  — Security

Why Secrets Should Not Be Committed

A secret is private information, such as an API key or password.

If I commit a secret to Git, other people may see it if they have access to my repository.

Deleting the secret in a later commit does not remove it from the old commit history.

I use ".gitignore" to stop Git from tracking private files like ".env".

I can use "git check-ignore -v" to check which rule ignores a file.

For sharing an example of my environment settings, I use "config.example.env" with fake values instead of real secrets.

If I accidentally commit a real secret, I should remove it from the repository and change or revoke the secret as soon as possible.

Security is important because private keys and passwords should stay private.