# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-byte-counter
Version:        0.1.0
Release:        %autorelease
Summary:        Count bytes passing through a stream
License:        MIT
URL:            sindresorhus/byte-counter
VCS:            git:sindresorhus/byte-counter.git
#!RemoteAsset:  sha256:46f11c6dd46b6db1b6bd0477d66b324938b6922dcd3cac76546db52889efd1b8
Source0:        https://registry.npmjs.org/byte-counter/-/byte-counter-0.1.0.tgz
Provides:       npm(byte-counter) = 0.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Count bytes passing through a stream

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/byte-counter/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/byte-counter/package.json

%files
%{_prefix}/lib/node_modules/byte-counter

%changelog
%autochangelog
