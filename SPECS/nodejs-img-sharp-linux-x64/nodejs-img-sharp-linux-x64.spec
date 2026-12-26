# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-img-sharp-linux-x64
Version:        0.35.5
Release:        %autorelease
Summary:        Prebuilt sharp for use with Linux (glibc) x64
License:        Apache-2.0
URL:            https://sharp.pixelplumbing.com
VCS:            git:https://github.com/lovell/sharp.git
#!RemoteAsset:  sha256:556787285d3244c07686a355de5b5a4c4d0019a12785bf24764e756a96ea3334
Source0:        https://registry.npmjs.org/@img/sharp-linux-x64/-/sharp-linux-x64-0.35.5.tgz
Provides:       npm(@img/sharp-linux-x64) = 0.35.5
ExclusiveArch:  x86_64

BuildRequires:  nodejs
Requires:       nodejs

%description
Prebuilt sharp for use with Linux (glibc) x64

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@img
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@img/sharp-linux-x64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@img/sharp-linux-x64/package.json

%files
%{_prefix}/lib/node_modules/@img/sharp-linux-x64

%changelog
%autochangelog
