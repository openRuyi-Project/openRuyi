# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pass
Version:        1.7.4
Release:        %autorelease
Summary:        The standard Unix password manager
License:        GPL-2.0-or-later
URL:            https://www.passwordstore.org/
#!RemoteAsset:  sha256:ff00bd2db86d8be722fc674f40abdc9b88701e47396378b15a4222c63c1d5243
Source0:        https://github.com/zx2c4/password-store/archive/refs/tags/%{version}.tar.gz#/password-store-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  bash
BuildRequires:  coreutils
BuildRequires:  gnupg
BuildRequires:  make
BuildRequires:  sed
BuildRequires:  tree
BuildRequires:  util-linux
BuildRequires:  which

Provides:       password-store = %{version}

Requires:       bash
Requires:       coreutils
Requires:       gnupg
Requires:       tree
Requires:       util-linux
Requires:       which

Recommends:     git
Recommends:     qrencode
Recommends:     wl-clipboard

%description
Password management should be simple and follow Unix philosophy. With pass, each
password lives inside of a gpg encrypted file whose filename is the title of
the website or resource that requires the password. These encrypted files may be
organized into meaningful folder hierarchies, copied from computer to computer,
and in general manipulated using standard command line file management utilities.

%prep
%autosetup -n password-store-%{version}

%build
# Nothing to compile

%install
%make_install PREFIX=%{_prefix} LIBDIR=%{_prefix}/lib WITH_ALLCOMP=yes

%check
%{buildroot}%{_bindir}/pass --version
GNUPGHOME="$(mktemp -d)"
PASSWORD_STORE_DIR="$(mktemp -d)"
export GNUPGHOME PASSWORD_STORE_DIR
chmod 700 "${GNUPGHOME}"
gpg --batch --passphrase '' --quick-generate-key "pass-test <test@example.invalid>" default default never
%{buildroot}%{_bindir}/pass init test@example.invalid
printf 's3cr3t\n' | %{buildroot}%{_bindir}/pass insert -m repo/token
test "$(%{buildroot}%{_bindir}/pass show repo/token)" = "s3cr3t"
gpgconf --kill all || true
rm -rf "${GNUPGHOME}" "${PASSWORD_STORE_DIR}"

%files
%license COPYING
%doc README
%{_bindir}/pass
%dir %{_prefix}/lib/password-store
%dir %{_prefix}/lib/password-store/extensions
%{_mandir}/man1/pass.1*
%{_datadir}/bash-completion/completions/pass
%{_datadir}/fish/vendor_completions.d/pass.fish
%{_datadir}/zsh/site-functions/_pass

%changelog
%autochangelog
