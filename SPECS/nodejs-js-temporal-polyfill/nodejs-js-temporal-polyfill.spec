# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-js-temporal-polyfill
Version:        0.5.1
Release:        %autorelease
Summary:        Polyfill for Temporal (https://github.com/tc39/proposal-temporal), an ECMA TC39 Stage 3 proposal
License:        ISC
URL:            https://github.com/js-temporal/temporal-polyfill
VCS:            git:https://github.com/js-temporal/temporal-polyfill.git
#!RemoteAsset:  sha256:f389895f905471d011f23d09cf6666f7462a2ef0b93e411409c0333bebbc25fa
Source0:        https://registry.npmjs.org/@js-temporal/polyfill/-/polyfill-0.5.1.tgz
Provides:       npm(@js-temporal/polyfill) = 0.5.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(jsbi) = 4.3.2
Requires:       npm(jsbi) = 4.3.2

%description
Polyfill for Temporal (https://github.com/tc39/proposal-temporal), an ECMA TC39 Stage 3 proposal

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@js-temporal
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@js-temporal/polyfill/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@js-temporal/polyfill/package.json

%files
%{_prefix}/lib/node_modules/@js-temporal/polyfill

%changelog
%autochangelog
