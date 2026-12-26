# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-types-retry
Version:        0.12.0
Release:        %autorelease
Summary:        TypeScript definitions for retry
License:        MIT
URL:            https://github.com/DefinitelyTyped/DefinitelyTyped
VCS:            git:https://github.com/DefinitelyTyped/DefinitelyTyped.git
#!RemoteAsset:  sha256:54acac85ad170560cf51fb0712461874c5d8250edc99d82f57668a8b1f714a48
Source0:        https://registry.npmjs.org/@types/retry/-/retry-0.12.0.tgz
Provides:       npm(@types/retry) = 0.12.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
TypeScript definitions for retry

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@types
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@types/retry/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@types/retry/package.json

%files
%{_prefix}/lib/node_modules/@types/retry

%changelog
%autochangelog
