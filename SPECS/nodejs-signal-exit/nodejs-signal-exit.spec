# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-signal-exit
Version:        4.1.0
Release:        %autorelease
Summary:        when you want to fire an event no matter how a process exits.
License:        ISC
URL:            https://github.com/tapjs/signal-exit
VCS:            git:https://github.com/tapjs/signal-exit.git
#!RemoteAsset:  sha256:af97a9ebca41cd6d6e35a169d49e351581e541c929bd898af16d735699eafb48
Source0:        https://registry.npmjs.org/signal-exit/-/signal-exit-4.1.0.tgz
Provides:       npm(signal-exit) = 4.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
when you want to fire an event no matter how a process exits.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/signal-exit/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/signal-exit/package.json

%files
%{_prefix}/lib/node_modules/signal-exit

%changelog
%autochangelog
