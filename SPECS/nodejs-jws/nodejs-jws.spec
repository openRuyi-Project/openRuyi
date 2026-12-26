# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-jws
Version:        4.0.1
Release:        %autorelease
Summary:        Implementation of JSON Web Signatures
License:        MIT
URL:            https://github.com/brianloveswords/node-jws
VCS:            git:https://github.com/brianloveswords/node-jws.git
#!RemoteAsset:  sha256:f633641f1916bde8448c3c21d020edc5f9566b61e59660f9ebe8c0329e3401dc
Source0:        https://registry.npmjs.org/jws/-/jws-4.0.1.tgz
Provides:       npm(jws) = 4.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(jwa) = 2.0.2
BuildRequires:  npm(safe-buffer) = 5.2.1
Requires:       npm(jwa) = 2.0.2
Requires:       npm(safe-buffer) = 5.2.1

%description
Implementation of JSON Web Signatures

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/jws/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/jws/package.json

%files
%{_prefix}/lib/node_modules/jws

%changelog
%autochangelog
