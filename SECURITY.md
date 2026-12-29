# Security

## Reporting a vulnerability

Open a private report through GitHub: **Security → Report a vulnerability** on this repository,
or email the maintainer listed on the GitHub profile.

Please include the version, the command you ran, and what happened.

## Scope

reelpull downloads media from public links and shells out to `yt-dlp`. It does not run
downloaded files. Report anything that lets a remote link execute code, write outside the
output directory, or leak local data.

## Supported versions

The latest release on the `main` branch.
