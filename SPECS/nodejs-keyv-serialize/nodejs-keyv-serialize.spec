# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-keyv-serialize
Version:        1.1.1
Release:        %autorelease
Summary:        Serialization for Keyv
License:        MIT
URL:            https://github.com/jaredwray/keyv
VCS:            git:https://github.com/jaredwray/keyv.git
#!RemoteAsset:  sha256:e37927a4319ab1069e74b78338f09b1fa7f4c6d08174937e221427a322c18dbb
Source0:        https://registry.npmjs.org/@keyv/serialize/-/serialize-1.1.1.tgz
Provides:       npm(@keyv/serialize) = 1.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Serialization for Keyv

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@keyv
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@keyv/serialize/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@keyv/serialize/package.json

%files
%{_prefix}/lib/node_modules/@keyv/serialize

%changelog
%autochangelog
