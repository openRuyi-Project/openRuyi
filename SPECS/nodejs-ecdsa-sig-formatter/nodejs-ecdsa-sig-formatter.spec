# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ecdsa-sig-formatter
Version:        1.0.11
Release:        %autorelease
Summary:        Translate ECDSA signatures between ASN.1/DER and JOSE-style concatenation
License:        Apache-2.0
URL:            ssh://git@github.com/Brightspace/node-ecdsa-sig-formatter
VCS:            git:ssh://git@github.com/Brightspace/node-ecdsa-sig-formatter.git
#!RemoteAsset:  sha256:3250f1295f7d209b5d0e06033c45fe84204a05aa7b0f6e8780ba7bc396ad5f99
Source0:        https://registry.npmjs.org/ecdsa-sig-formatter/-/ecdsa-sig-formatter-1.0.11.tgz
Provides:       npm(ecdsa-sig-formatter) = 1.0.11
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(safe-buffer) = 5.2.1
Requires:       npm(safe-buffer) = 5.2.1

%description
Translate ECDSA signatures between ASN.1/DER and JOSE-style concatenation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ecdsa-sig-formatter/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ecdsa-sig-formatter/package.json

%files
%{_prefix}/lib/node_modules/ecdsa-sig-formatter

%changelog
%autochangelog
