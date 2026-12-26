# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-koromix-koffi-linux-riscv64
Version:        3.1.1
Release:        %autorelease
Summary:        @koromix/koffi-linux-riscv64
License:        MIT
URL:            https://www.npmjs.com/package/@koromix/koffi-linux-riscv64
VCS:            git:https://www.npmjs.com/package/@koromix/koffi-linux-riscv64.git
#!RemoteAsset:  sha256:541b54849381f3eb953daeebb9f32a83742fac24358e42163e11a3f3e50c683b
Source0:        https://registry.npmjs.org/@koromix/koffi-linux-riscv64/-/koffi-linux-riscv64-3.1.1.tgz
Provides:       npm(@koromix/koffi-linux-riscv64) = 3.1.1
ExclusiveArch:  riscv64

BuildRequires:  nodejs
Requires:       nodejs

%description
@koromix/koffi-linux-riscv64

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@koromix
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@koromix/koffi-linux-riscv64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@koromix/koffi-linux-riscv64/package.json

%files
%{_prefix}/lib/node_modules/@koromix/koffi-linux-riscv64

%changelog
%autochangelog
