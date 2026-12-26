# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-storage
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Storage hub (ctx.storage): named backend registry plus mounted data-form facilities for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:4e2b258d4974c7af411becad5f5f504fa3ddaee45ba295f15cb0a99389181b9d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-storage/-/dsh-storage-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Storage hub (ctx.storage): named backend registry plus mounted data-form facilities for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage

%changelog
%autochangelog
