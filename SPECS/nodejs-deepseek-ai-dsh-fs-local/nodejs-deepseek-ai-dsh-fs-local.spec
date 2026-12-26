# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-fs-local
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Local-filesystem implementation of the DeepSeek Harness filesystem seam (ctx.fs)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f0353538ed732ccb4e3695e73f5adfbb2316db4142dbd19f230939013d5e4356
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-fs-local/-/dsh-fs-local-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-fs-local) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(chokidar) = 5.0.0
BuildRequires:  npm(koffi) = 3.1.1
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-fs-patch) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(chokidar) = 5.0.0
Requires:       npm(koffi) = 3.1.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-fs-patch) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Local-filesystem implementation of the DeepSeek Harness filesystem seam (ctx.fs)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-local/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-local/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-local

%changelog
%autochangelog
